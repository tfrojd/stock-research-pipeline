"""Write company_record.schema.json from the Pydantic models."""

import json
from pathlib import Path

from src.analysis.schemas.record import CompanyRecord

SCHEMA_PATH = Path(__file__).with_name("company_record.schema.json")


def build_schema() -> dict:
    schema = CompanyRecord.model_json_schema()
    schema["$schema"] = "https://json-schema.org/draft/2020-12/schema"
    schema["$id"] = "company_record.schema.json"
    return schema


def render() -> str:
    return json.dumps(build_schema(), indent=2, ensure_ascii=False, sort_keys=True) + "\n"


if __name__ == "__main__":
    SCHEMA_PATH.write_text(render(), encoding="utf-8")
    print(f"wrote {SCHEMA_PATH}")
