# SPDX-License-Identifier: Apache-2.0
"""Deterministic scorer for polyglot-json-repair Par Bot baseline."""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "par_bot"))
from repair import repair_json  # type: ignore[import-not-found]


def run_eval() -> dict[str, object]:
    data = json.loads((ROOT / "fixtures" / "torture_cases.json").read_text(encoding="utf-8"))
    cases = data["cases"]
    passed = 0
    for c in cases:
        try:
            got = repair_json(c["input"])
            if got == c["expected"]:
                passed += 1
        except Exception:
            pass
    return {"passed": passed, "total": len(cases), "ratio": round(passed / len(cases), 4)}


if __name__ == "__main__":
    print(json.dumps(run_eval(), indent=2))
