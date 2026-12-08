import datetime as dt

import pytest

from src.ingest.store import Store
from src.validate import checks as C
from src.validate.corrections import CorrectionsError, apply_corrections, parse_corrections
from src.validate.run import validate

REF = {
    "price_currency": "SEK",
    "sources": [{"source_id": "S1", "title": "Annual report"}],
    "facts": [
        {"name": "earnings_per_share", "period": "FY2025", "value": 0.5, "currency": "EUR", "unit": "units",
         "source_id": "S1"},
        {"name": "profit_to_equity_holders", "period": "FY2025", "value": 50000, "currency": "EUR",
         "unit": "thousands", "source_id": "S1"},
    ],
}
RELABEL = {"id": "C1", "type": "relabel_currency",
           "scope": {"from": "EUR", "to": "SEK", "report_types": ["year"], "periods": "all"},
           "reason": "values are SEK", "source_id": "S1", "added": "2026-11-18", "added_by": "owner"}
OVERRIDE = {"id": "C2", "type": "override_value",
            "scope": {"report_type": "year", "period": "FY2025", "field": "earnings_per_share",
                      "value": 0.5, "currency": "EUR", "unit": "units"},
            "reason": "share basis", "source_id": "S1", "added": "2026-11-18", "added_by": "owner"}


def row(**kw):
    # SEK values labelled EUR (rate 11): profit 550m SEK on 100m shares, EPS wrong basis.
    base = {"year": 2025, "period": 5, "currency": "EUR", "earnings_per_share": 4.0,
            "profit_to_equity_holders": 550.0, "number_of_shares": 100.0, "revenues": 1000.0,
            "total_assets": 900.0, "total_equity": 700.0, "cash_and_equivalents": 100.0}
    return {**base, **kw}


def v1_for(r):
    return C.v1_currency_vs_company_eps(C.Snapshot("T", 1, dt.date(2026, 11, 18), [r], reference=REF,
                                                   listing_currency="SEK"))


# -- loader --

def test_loader_accepts_valid_entries():
    cs = parse_corrections([RELABEL, OVERRIDE], REF)
    assert [c.id for c in cs] == ["C1", "C2"]
    assert cs[0].scope.from_ == "EUR"


def test_loader_rejects_unknown_source_id():
    with pytest.raises(CorrectionsError, match="source_id"):
        parse_corrections([{**RELABEL, "source_id": "NOPE"}], REF)


def test_loader_rejects_missing_source_id():
    entry = {k: v for k, v in RELABEL.items() if k != "source_id"}
    with pytest.raises(CorrectionsError, match="source_id"):
        parse_corrections([entry], REF)


def test_loader_rejects_unknown_type():
    with pytest.raises(CorrectionsError):
        parse_corrections([{**RELABEL, "type": "scale_value"}], REF)


def test_loader_rejects_override_without_matching_fact():
    bad = {**OVERRIDE, "scope": {**OVERRIDE["scope"], "value": 0.51}}
    with pytest.raises(CorrectionsError, match="does not equal"):
        parse_corrections([bad], REF)


def test_loader_matches_fact_across_units():
    o = {**OVERRIDE, "scope": {**OVERRIDE["scope"], "field": "profit_to_equity_holders",
                               "value": 50.0, "unit": "millions"}}
    assert parse_corrections([o], REF)[0].scope.value == 50.0


def test_loader_rejects_duplicate_ids_and_bad_period():
    with pytest.raises(CorrectionsError, match="duplicate"):
        parse_corrections([RELABEL, RELABEL], REF)
    with pytest.raises(CorrectionsError):
        parse_corrections([{**OVERRIDE, "scope": {**OVERRIDE["scope"], "period": "Q4-2025"}}], REF)


# -- apply --

def test_relabel_and_override_apply_and_tag_fields():
    raw = row()
    cs = parse_corrections([OVERRIDE, RELABEL], REF)  # order in file does not matter
    v1 = v1_for(raw)
    assert v1.blocks
    out, report = apply_corrections({"year": [raw]}, cs, v1, C.implied_fx(v1))
    r = out["year"][0]
    assert raw["currency"] == "EUR" and raw["earnings_per_share"] == 4.0  # raw untouched
    assert r["currency"] == "SEK"
    assert r["earnings_per_share"] == pytest.approx(0.5 * 11.0)
    assert r["_corrections"] == {"currency": ["C1"], "earnings_per_share": ["C2"]}
    change = report[1]["changes"][0]
    assert change["rate"] == pytest.approx(11.0) and change["rate_source"]
    assert v1_for(r).status == "pass"


def test_override_without_rate_is_not_applied():
    cs = parse_corrections([OVERRIDE], REF)
    out, report = apply_corrections({"year": [row(currency="SEK")]}, cs, v1_for(row()), {})
    assert report[0]["status"] == "not_applied"
    assert out["year"][0]["earnings_per_share"] == 4.0


def test_stale_relabel_when_raw_v1_passes():
    good = row(currency="EUR", earnings_per_share=0.5, profit_to_equity_holders=50.0)
    v1 = v1_for(good)
    assert v1.status == "pass"
    out, report = apply_corrections({"year": [good]}, parse_corrections([RELABEL], REF), v1, C.implied_fx(v1))
    assert report[0]["status"] == "stale"
    assert out["year"][0]["currency"] == "EUR"


def test_stale_override_when_raw_value_already_equal():
    raw = row(earnings_per_share=5.5)
    cs = parse_corrections([RELABEL, OVERRIDE], REF)
    v1 = v1_for(raw)
    _, report = apply_corrections({"year": [raw]}, cs, v1, C.implied_fx(v1))
    assert [e["status"] for e in report] == ["applied", "stale"]


# -- end to end through validate() --

def _store_with(r):
    store = Store()
    store.add_instrument({"insId": 1, "ticker": "T"}, dt.date(2026, 11, 18), dt.datetime(2026, 11, 18))
    store.add_reports(1, "year", [r], dt.date(2026, 11, 18), dt.datetime(2026, 11, 18))
    return store


def _company(tmp_path, corrections_yaml):
    import yaml
    d = tmp_path / "T"
    d.mkdir()
    (d / "reference.yaml").write_text(yaml.safe_dump(REF))
    (d / "corrections.yaml").write_text(yaml.safe_dump({"corrections": corrections_yaml}))
    return tmp_path


def test_raw_failure_shows_as_corrected(tmp_path):
    store = _store_with(row())
    run = validate(store, 1, "T", dt.date(2026, 11, 18), companies_dir=_company(tmp_path, [RELABEL, OVERRIDE]))
    raw_v1, corr_v1 = run.raw[0], run.corrected[0]
    assert raw_v1.blocks
    assert corr_v1.status == "corrected" and not corr_v1.blocks
    assert corr_v1.details["correction_ids"] == ["C1", "C2"]
    assert corr_v1.details["raw_status"] == "fail"
    kinds = store.con.execute(
        "SELECT run_kind, status FROM validation_results WHERE check_id = 'V1' ORDER BY run_kind DESC").fetchall()
    assert kinds == [("raw", "fail"), ("corrected", "corrected")]


def test_stale_correction_warns(tmp_path):
    good = row(earnings_per_share=0.5, profit_to_equity_holders=50.0)
    run = validate(_store_with(good), 1, "T", dt.date(2026, 11, 18), companies_dir=_company(tmp_path, [RELABEL]))
    vc = run.corrected[-1]
    assert vc.check_id == "VC" and vc.status == "warn" and "stale correction C1" in vc.message
    assert run.corrected[0].status == "pass"


def test_without_corrections_file_runs_match(tmp_path):
    import yaml
    (tmp_path / "T").mkdir()
    (tmp_path / "T" / "reference.yaml").write_text(yaml.safe_dump(REF))
    run = validate(_store_with(row()), 1, "T", dt.date(2026, 11, 18), companies_dir=tmp_path)
    assert [r.status for r in run.raw] == [r.status for r in run.corrected[:-1]]
    assert run.corrected[-1].status == "skip"


# -- downgrade_to_warning ---------------------------------------------------------

REF2 = {**REF, "sources": [*REF["sources"], {"source_id": "S2", "title": "Other report"}]}
DOWN = {"id": "C9", "type": "downgrade_to_warning", "scope": {"check": "V3", "periods": ["Q1-2025"]},
        "reason": "company figures disagree", "source_id": "S1", "also_sources": ["S2"],
        "added": "2026-11-19", "added_by": "owner"}


def _v3(*failures):
    status = "fail" if failures else "pass"
    return C.CheckResult("V3", "Internal consistency", "block", status, "; ".join(failures),
                         {"failures": list(failures)})


def test_downgrade_loader_checks_sources_and_scope():
    assert parse_corrections([DOWN], REF2)[0].scope.periods == ["Q1-2025"]
    with pytest.raises(CorrectionsError, match="S2"):
        parse_corrections([DOWN], REF)  # also_sources must exist too
    with pytest.raises(CorrectionsError):
        parse_corrections([{**DOWN, "scope": {"check": "V1", "periods": ["Q1-2025"]}}], REF2)


def test_downgrade_turns_only_failure_into_warning_without_changing_values():
    from src.validate.corrections import apply_downgrades
    cs = parse_corrections([DOWN], REF2)
    out, rep = apply_downgrades([_v3("Q1-2025: EPS x company weighted shares = 225.8 vs profit 266.4")], cs)
    r = out[0]
    assert (r.status, r.severity) == ("warn", "warn") and not r.blocks
    assert r.details["downgraded_by"] == ["C9"] and r.details["failures"] == []
    assert rep[0]["status"] == "applied" and rep[0]["changes"][0]["field"] == "status"
    # Row corrections are untouched by a downgrade.
    rows, rep2 = apply_corrections({"year": [row()]}, cs, v1_for(row()), {})
    assert rows["year"][0] == row() and rep2 == []


def test_downgrade_leaves_other_failures_blocking():
    from src.validate.corrections import apply_downgrades
    out, _ = apply_downgrades([_v3("FY2024: x", "Q1-2025: y")], parse_corrections([DOWN], REF2))
    r = out[0]
    assert r.blocks and r.details["failures"] == ["FY2024: x"] and r.details["downgraded"] == ["Q1-2025: y"]


def test_downgrade_is_stale_when_the_failure_disappears():
    from src.validate.corrections import apply_downgrades
    from src.validate.run import corrections_check
    out, rep = apply_downgrades([_v3()], parse_corrections([DOWN], REF2))
    assert out[0].status == "pass" and rep[0]["status"] == "stale"
    vc = corrections_check(rep)
    assert vc.status == "warn" and "stale correction C9" in vc.message
