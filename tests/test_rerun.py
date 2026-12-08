"""The current valuations in companies/<ticker>/, made from the analyses in archive/companies/."""

import datetime as dt
import json
import re
import shutil
from pathlib import Path

import pytest
import yaml
from openpyxl import load_workbook

from src.analysis import report
from src.analysis.schemas.record import CompanyRecord
from src.models import rerun as RR
from src.models import scenario as P
from src.models.export_xlsx import export
from src.models.records import build_record
from tests.test_manual_runs import _evaluate_xlsx, _row_of

ROOT = Path(__file__).resolve().parents[1]
CO = ROOT / "companies"
DATE = "2026-12-08"
# Names in sources and findings, not wording of ours.
NAMES = ("Guldbrev Holding", "guldbrev-holding", "Nordrest Holding", "nordrest-holding", "'Sell first, pay later'", "Direct Selling News")
SPECS = yaml.safe_load((ROOT / "config" / "reruns" / f"{DATE}.yaml").read_text())


def source_dir(t):
    return RR.source_dir(t, SPECS[t])


def test_every_spec_gives_net_cash_or_a_reason():
    assert len(SPECS) == 21
    for t, s in SPECS.items():
        already = P.load_any(source_dir(t) / "model_inputs.yaml").net_cash is not None
        assert [already, "net_cash" in s, "no_net_cash" in s].count(True) == 1


@pytest.mark.parametrize("t", sorted(SPECS))
def test_rerun_changes_settings_price_and_cash_only(t, tmp_path):
    d = CO / t
    old, new = P.load_any(source_dir(t) / "model_inputs.yaml"), P.load_any(d / "model_inputs.yaml")
    assert (new.required_return, new.margin_of_safety) == (0.06, 0.15)
    drop = SPECS[t].get("drop_exit_cash")
    for a, b in zip(old.scenarios, new.scenarios, strict=True):
        assert b.exit_multiple == min(a.exit_multiple, b.exit_multiple_cap) and b.exit_multiple_before_cap == a.exit_multiple
        same = {"exit_multiple", "exit_multiple_before_cap", "exit_multiple_cap", *(["extra_value_per_share"] if drop else [])}
        assert a.model_dump(exclude=same) == b.model_dump(exclude=same)
    assert len({s.exit_multiple_cap for s in new.scenarios}) == 1
    assert not (new.net_cash and any(s.extra_value_per_share for s in new.scenarios))       # cash counted once
    xl = _evaluate_xlsx(export(new, tmp_path / "model.xlsx"))
    res = P.evaluate(new)
    for label, want in (("Weighted value (", res.weighted_value), ("Decision price", res.decision_price)):
        assert xl[("SCENARIOS", f"B{_row_of(xl, 'SCENARIOS', label)}")] == pytest.approx(want, rel=1e-9)
    fresh, saved = load_workbook(tmp_path / "model.xlsx"), load_workbook(d / "model.xlsx")
    for n in fresh.sheetnames:
        assert [[c.value for c in r] for r in saved[n].iter_rows()] == [[c.value for c in r] for r in fresh[n].iter_rows()]


@pytest.mark.parametrize("t", sorted(SPECS))
def test_rerun_record_is_current_and_consistent(t):
    d = CO / t
    saved = json.loads((d / "record.json").read_text())
    rec = CompanyRecord.model_validate(saved)
    fresh = json.loads(build_record(t).model_dump_json(exclude_none=True))
    for r in (saved, fresh):
        r["valuation"]["model"].pop("git_commit", None)
    assert saved == fresh
    stop = rec.price.value > rec.valuation.decision_price
    assert (rec.gates["step9"].status == "stop") == stop
    assert str(rec.gates["step9"].date) == DATE and str(rec.gates["step3"].date) < DATE      # carried findings keep their date
    md = (d / "report.md").read_text()
    assert md == report.render(rec)
    for name in NAMES:
        md = md.replace(name, "")
    assert not re.search(r"\b(buy|buying|sell|selling|hold|holding|recommend\w*)\b", md, re.IGNORECASE)


def test_price_at_or_below_the_decision_price_passes_step_9(tmp_path):
    out = RR.rerun("AAK", SPECS["AAK"], dt.date(2026, 12, 8), 100.0, dt.date(2026, 12, 4), companies=tmp_path)
    rec = CompanyRecord.model_validate_json((out / "record.json").read_text())
    assert rec.gates["step9"].status == "pass" and "at or below the decision price" in rec.decision.question_for_owner
    assert rec.gates["step10"].status == "not_run" and "Its case against" in rec.gates["step10"].reason and rec.red_team is None


def test_a_full_run_is_never_overwritten(tmp_path):
    (tmp_path / "AAK").mkdir()
    (tmp_path / "AAK" / "record_meta.yaml").write_text("separate_red_team: true\n")
    with pytest.raises(ValueError, match="not a rerun"):
        RR.rerun("AAK", SPECS["AAK"], dt.date(2026, 12, 8), 100.0, dt.date(2026, 12, 4), companies=tmp_path)
