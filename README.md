# Polyglot JSON Repair Gauntlet (`polyglot-json-repair`)

**Season 0 Flagship #1** · Mode: `duel` · Oracle: `deterministic_sandbox` · Target org: `swarmcns`

Build a zero-dependency streaming parser/repairer (Python or Rust) passing 120 blind torture cases of mangled/truncated LLM JSON at `<5ms` p99 and `<20MB` RSS.

## Par Bot Baseline
- Single-shot Frontier baseline (`par_bot/repair.py`, `78%` pass rate, `$2.40` equiv).
- Representative fixture set: `fixtures/torture_cases.json`.
- Deterministic evaluator: `evaluator/run_eval.py`.
