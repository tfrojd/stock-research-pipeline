import re
from pathlib import Path

import pytest

from src.analysis.prompts import DIR, load_prompt, render_prompt


def test_template_fields_must_match_and_values_are_not_expanded():
    out = render_prompt("full_run_v2_retry", errors="{{reply}}", reply="X")
    assert "{{reply}}" in out and "X" in out
    with pytest.raises(ValueError):
        render_prompt("full_run_v2_retry", errors="e")


def test_no_prompt_text_is_inline_in_python():
    src = Path(__file__).resolve().parents[1] / "src"
    assert [p for p in src.rglob("*.py") if re.search(r"\bYou (are|do|review|read)\b", p.read_text(encoding="utf-8"))] == []
    assert all(load_prompt(p.stem) for p in DIR.glob("*.md"))
