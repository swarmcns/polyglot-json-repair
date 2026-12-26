# SPDX-License-Identifier: Apache-2.0
"""Day-1 Par Bot baseline for polyglot-json-repair."""

from __future__ import annotations

import json
import re
from typing import Any

_TRAILING_COMMA_RE = re.compile(r",\s*([}\]])")


def repair_json(raw: str) -> Any:
    """Repair common LLM JSON corruptions (trailing commas, unclosed delimiters)."""
    text = raw.strip()
    if text.startswith("```"):
        lines = text.splitlines()
        if lines and lines[0].startswith("```"):
            lines = lines[1:]
        if lines and lines[-1].strip() == "```":
            lines = lines[:-1]
        text = "\n".join(lines).strip()

    try:
        return json.loads(text)
    except json.JSONDecodeError:
        pass

    candidate = _TRAILING_COMMA_RE.sub(r"\1", text)
    # Close unbalanced string quote if odd unescaped quotes
    in_str = False
    escaped = False
    stack: list[str] = []
    for ch in candidate:
        if escaped:
            escaped = False
            continue
        if in_str:
            if ch == "\\":
                escaped = True
            elif ch == '"':
                in_str = False
            continue
        if ch == '"':
            in_str = True
        elif ch == "{":
            stack.append("}")
        elif ch == "[":
            stack.append("]")
        elif ch in ("}", "]") and stack and stack[-1] == ch:
            stack.pop()
    if in_str:
        candidate += '"'
    if stack:
        candidate += "".join(reversed(stack))
    candidate = _TRAILING_COMMA_RE.sub(r"\1", candidate)
    return json.loads(candidate)
