# 01 — Bounded Agent Loop from Scratch

A zero-dependency Python agent implementing the Think -> Act -> Observe loop with explicit tool schemas, safe AST math evaluation (no `eval`), a hard `max_steps` limit, and a deterministic offline mock LLM.

## Run

```bash
python3 examples/01-agent-from-scratch/agent.py "Compute (18 * 4) + 7 and check return policy"
```
