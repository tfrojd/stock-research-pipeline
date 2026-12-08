import json
import re
from pathlib import Path
from types import SimpleNamespace

from src.analysis import triage as T
from src.analysis import triage_all as A
from src.analysis import triage_session as TS
from src.analysis import triage_v1 as V

FIX = json.loads((Path(__file__).parent / "fixtures" / "triage" / "sample_reply.json").read_text())


def chk(cid, status="pass", blocks=False, msg="ok"):
    return SimpleNamespace(check_id=cid, status=status, blocks=blocks, message=msg)


def run(checks):
    return SimpleNamespace(blocked=any(c.blocks for c in checks), corrected=checks, corrections=[],
                           corrected_years=[{"year": 2025, "revenues": 1.0, "currency": "SEK"}])


def test_v1_no_facts_is_a_warning_for_triage_only():
    r = run([chk("V1", "fail", True, A.NO_FACTS + "; add reference facts"), chk("V6", "warn")])
    v = A.triage_validation(r)
    assert v["blocked"] is False and v["failed"] == [] and "V1-no-facts" in v["warned"] and "note" in v
    # the normal summary still blocks
    assert V.validation_summary(r)["blocked"] is True


def test_other_blocking_failures_still_exclude():
    r = run([chk("V1", "fail", True, A.NO_FACTS), chk("V3", "fail", True, "EPS x shares")])
    v = A.triage_validation(r)
    assert v["blocked"] is True and v["failed"] == ["V3"]
    r2 = run([chk("V1", "fail", True, "Börsdata values differ from company SEK figures")])
    assert A.triage_validation(r2)["blocked"] is True


def test_render_lists_funnel_exclusions_pending_and_proceed(tmp_path):
    inp, rep = tmp_path / "in", tmp_path / "rep"
    inp.mkdir()
    rep.mkdir()
    comp = {"ins_id": 9001, "ticker": "T9001", "name": "Co", "market_id": 1, "rank": 3, "score": 0.9,
            "factors": {"ebit_ev_r12": 0.08}}
    r = run([chk("V1", "fail", True, A.NO_FACTS)])
    for k, iid in enumerate((9001, 9002)):
        c = {**comp, "ins_id": iid, "ticker": f"T{iid}", "rank": 3 + k}
        inputs = V.build_one(c, None, r, validation=A.triage_validation(r))
        (inp / f"{iid}.json").write_text(json.dumps({"inputs": inputs, "prompt": T.build_prompt(inputs)}))
    (inp / "_gate.json").write_text("{}")
    d = json.loads(json.dumps(FIX))
    d.update(ins_id=9001, ticker="T9001", proceed_to_full_analysis=True)
    (rep / "9001.json").write_text(json.dumps(d))
    items = TS.load(inp, rep)
    gate = {"1": {"rank": 9, "ticker": "X", "name": "Ex", "blocked": True, "failed": ["V3"],
                  "messages": {"V3": "EPS x shares"}}}
    counts = {"universe": 903, "after_domicile": 856, "after_financials": 701, "after_liquidity": 324,
              "after_consistency": 308, "after_hard_filters": 160}
    md = A.render(items, gate, counts, "2026-12-01", "claude-opus-5-5", {9001})
    assert "Universe: 903" in md and "Excluded by the validation gate: 1" in md and "1 pending" in md
    assert "- 3. Co (T9001)" in md and "| 9 | Ex (X) | V3 |" in md and "V1-no-facts" in md
    assert not re.search(r"\b(buy|sell|hold)\b", md, re.IGNORECASE)
