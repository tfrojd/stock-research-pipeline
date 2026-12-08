"""All prompt text sent to an LLM by pipeline code, one Markdown file per prompt.

- `<name>.md` is a system prompt, sent as it stands (without the final newline).
- `<name>_user.md` is the user-message template; `{{field}}` is filled in by code.

A prompt change needs a new version and file, so saved replies stay traceable.
"""

from __future__ import annotations

import re
from pathlib import Path

DIR = Path(__file__).resolve().parent


def load_prompt(name: str) -> str:
    return (DIR / f"{name}.md").read_text(encoding="utf-8").removesuffix("\n")


def render_prompt(name: str, **fields: str) -> str:
    """Fill a template in one pass, so `{{...}}` inside a value is never expanded."""
    text = load_prompt(name)
    wanted = set(re.findall(r"\{\{(\w+)\}\}", text))
    if wanted != set(fields):
        raise ValueError(f"prompt {name}: template fields {sorted(wanted)}, given {sorted(fields)}")
    return re.sub(r"\{\{(\w+)\}\}", lambda m: fields[m.group(1)], text)
