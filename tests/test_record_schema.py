import copy
import json
from pathlib import Path

import jsonschema
import pytest
from pydantic import ValidationError

from src.analysis.schemas import export
from src.analysis.schemas.record import CompanyRecord

ROOT = Path(__file__).resolve().parents[1]
EXAMPLE = json.loads((ROOT / "archive/companies/CARE/record.example.json").read_text())


def make(**changes):
    rec = copy.deepcopy(EXAMPLE)
    for path, value in changes.items():
        node = rec
        keys = path.split("__")
        for k in keys[:-1]:
            node = node[int(k)] if k.isdigit() else node[k]
        last = keys[-1]
        node[int(last) if last.isdigit() else last] = value
    return rec


def test_example_validates_with_pydantic():
    rec = CompanyRecord.model_validate(EXAMPLE)
    assert rec.valuation.decision_price == 25.0


def test_example_validates_with_json_schema():
    jsonschema.validate(EXAMPLE, export.build_schema())


def test_checked_in_schema_is_current():
    assert export.SCHEMA_PATH.read_text(encoding="utf-8") == export.render(), (
        "run: uv run python -m src.analysis.schemas.export"
    )


def test_probabilities_must_sum_to_one():
    with pytest.raises(ValidationError, match="sum to"):
        CompanyRecord.model_validate(make(scenarios__0__probability=0.4))


def test_weighted_value_must_match_scenarios():
    with pytest.raises(ValidationError, match="weighted_value"):
        CompanyRecord.model_validate(make(valuation__weighted_value=40.0, valuation__decision_price=30.0))


def test_decision_price_must_follow_margin_of_safety():
    with pytest.raises(ValidationError, match="decision_price"):
        CompanyRecord.model_validate(make(valuation__decision_price=28.0))


@pytest.mark.parametrize(
    "weighted, mos, decision, step",
    [  # documented manual runs, docs/manual-runs/README.md
        (67, 0.25, 50, 1.0),      # Duni
        (78, 0.30, 55, 1.0),      # Hacksaw
        (25.8, 0.20, 20.6, 0.1),  # flatexDEGIRO
        (67, 0.25, 50, 1.0),      # RugVista
        (33, 0.25, 25, 1.0),      # Careium
        (270, 0.25, 202, 1.0),    # Lundin Gold
        (100, 0.25, 75, 1.0),     # AcadeMedia
    ],
)
def test_documented_decision_prices_pass_the_rounding_rule(weighted, mos, decision, step):
    rec = make(
        scenarios=[],
        valuation__weighted_value=weighted,
        valuation__margin_of_safety={"value": mos},
        valuation__decision_price=decision,
        valuation__rounding_step=step,
    )
    CompanyRecord.model_validate(rec)


def test_stop_gate_needs_stop_type():
    with pytest.raises(ValidationError, match="stop_type"):
        CompanyRecord.model_validate(make(gates__step9={"status": "stop"}))


def test_unknown_gate_key_rejected():
    with pytest.raises(ValidationError, match="unknown gate"):
        CompanyRecord.model_validate(make(gates__step13={"status": "pass"}))


def test_fact_claim_needs_source():
    with pytest.raises(ValidationError, match="FACT claim"):
        CompanyRecord.model_validate(make(claims=[{"text": "Revenue grew", "tag": "FACT"}]))


def test_cited_source_must_exist():
    with pytest.raises(ValidationError, match="not in sources"):
        CompanyRecord.model_validate(
            make(claims=[{"text": "Revenue grew", "tag": "FACT", "source_ids": ["S9"]}])
        )


def test_scenario_inputs_must_match_declared_drivers():
    with pytest.raises(ValidationError, match="undeclared drivers"):
        CompanyRecord.model_validate(make(scenarios__0__inputs={"not_a_driver": 1.0}))


def test_extra_fields_rejected():
    with pytest.raises(ValidationError):
        CompanyRecord.model_validate(make(weighted_value=33.3))
