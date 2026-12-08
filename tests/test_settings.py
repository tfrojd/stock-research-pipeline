from pathlib import Path

import pytest
import yaml

from src.models import scenario as M
from src.models.settings import load_settings

CO = Path(__file__).resolve().parents[1] / "archive" / "companies"


def test_defaults_come_from_config_and_can_be_overridden():
    s = load_settings()
    assert (s.required_return, s.margin_of_safety) == (0.06, 0.15)       # the owner's choice, 2026-12-07
    d = M.read_inputs_yaml(CO / "CARE" / "model_inputs.yaml")
    del d["required_return"], d["margin_of_safety"]
    m = M.ModelInput.model_validate(d)
    assert (m.required_return, m.margin_of_safety) == (0.06, 0.15)
    assert M.ModelInput.model_validate({**d, "margin_of_safety": 0.3}).margin_of_safety == 0.3


@pytest.mark.parametrize("t, mos", [("DUNI", .25), ("HACK", .30), ("FDX", .20), ("RUG", .25), ("CARE", .25),
                                    ("ACAD", .25), ("LUG", .25)])
def test_manual_runs_pin_their_own_return_and_margin(t, mos):
    raw = yaml.safe_load((CO / t / "model_inputs.yaml").read_text())
    r = raw.get("required_return", raw.get("required_return_nominal"))
    assert r["value"] == 0.10 and raw["margin_of_safety"]["value"] == mos
