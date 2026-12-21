# 05 — Stateful Approval Workflow with SQLite Checkpointing

Demonstrates durable pause/resume execution for high-impact agent actions: the workflow drafts an action, persists a checkpoint in SQLite, pauses for human approval, and resumes idempotently without duplicating side effects.

## Run

```bash
python3 examples/05-stateful-approval-workflow/workflow.py
```
