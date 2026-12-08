import json

import pytest

from src.analysis import triage_all as A
from src.analysis import triage_compare as TC
from src.analysis import triage_run as R
from src.analysis.llm import load_config
from tests.test_triage_compare import FakeCaller, reply, row
from src.analysis import triage as T

M = "claude-haiku-5-5"


def test_default_model_comes_from_config(tmp_path):
    for stage in ("triage", "red_team", "full_run"):
        assert load_config(stage)["model"] == M and load_config(stage)["backend"] == "cli"
    assert load_config("triage")["effort"] == "medium" and load_config("red_team")["effort"] == "high"
    (tmp_path / "t.yaml").write_text("model: x\nbackend: other\neffort: medium\nworkers: 1\n")
    with pytest.raises(ValueError):
        load_config("triage", tmp_path / "t.yaml")


def test_outcomes_render_with_backend_totals_and_failures(tmp_path):
    ok = {"blocked": False, "failed": [], "warned": []}
    inputs = [T.build_inputs(row(i, i), [], ok) for i in (1, 2)]
    call = FakeCaller({(1, M): [(reply(1), "end_turn")], (2, M): [("bad", "end_turn"), ("bad", "end_turn")]})
    res = TC.run_saved(inputs, call, tmp_path, models=(M,), workers=1)
    counts = {k: 1 for k in ("universe", "after_domicile", "after_financials", "after_liquidity",
                             "after_consistency", "after_hard_filters")}
    md = A.render(R.as_items(inputs, res, M), {"1": {"blocked": False}}, counts, "2026-12-07", M, set(), screen="v1_1", totals="Calls: 3.",
                  inputs_name="v1_1_2026-12-07", backend="cli")
    assert "screen-v1.1" in md and "cli backend" in md and "Calls: 3." in md and T.PROMPT_VERSION in md
    assert "1 failed checks after the retry" in md and "session" not in md
    assert json.loads((tmp_path / f"2_{M}.json").read_text())["status"] == "schema_error"
    assert TC.run_saved(inputs, FakeCaller({}), tmp_path, models=(M,))      # finished pairs are reused
