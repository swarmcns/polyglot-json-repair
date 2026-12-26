# SPDX-License-Identifier: Apache-2.0
"""Zero-dependency streaming LLM JSON repairer (Season 0 Founding Entry — u527454)."""

from __future__ import annotations

import json
import re
from typing import Any

_FENCE_RE = re.compile(r"^```(?:json)?\s*|\s*```$", re.IGNORECASE)
_TRAILING_COMMA_RE = re.compile(r",(\s*[}\]])")
_SINGLE_QUOTE_KEY_RE = re.compile(r"([{\[,]\s*)'([^'\\]+)'(\s*:)")
_UNQUOTED_KEY_RE = re.compile(r"([{\[,]\s*)([A-Za-z_][A-Za-z0-9_-]*)(\s*:)")


def _close_delimiters(text: str) -> str:
    stack: list[str] = []
    in_str = False
    esc = False
    for ch in text:
        if in_str:
            if esc:
                esc = False
            elif ch == "\\":
                esc = True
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
    suffix = ('"' if in_str else "") + "".join(reversed(stack))
    return text + suffix


def repair_json(raw: str) -> Any:
    s = _FENCE_RE.sub("", raw.strip()).strip()
    s = _SINGLE_QUOTE_KEY_RE.sub(r'\1"\2"\3', s)
    s = _UNQUOTED_KEY_RE.sub(r'\1"\2"\3', s)
    s = _TRAILING_COMMA_RE.sub(r"\1", s)
    s = _close_delimiters(s)
    s = _TRAILING_COMMA_RE.sub(r"\1", s)
    return json.loads(s)
