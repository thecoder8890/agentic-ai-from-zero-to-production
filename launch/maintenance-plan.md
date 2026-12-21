# 30-Day Post-Launch & Ongoing Maintenance Plan

## Suggested 30-Day Cadence

- **Days 1–5**: Publish `v0.1.0`, verify remote CI (`quality.yml`, `docs.yml`), and triage initial community issues.
- **Days 6–10**: Complete upstream license/URL verification for Categories 01–07 (`verified_at` updates).
- **Days 11–15**: Complete upstream verification for Categories 08–14 and `data/resources.json`.
- **Days 16–20**: Incorporate community feedback, add TypeScript MCP/UI example, and tighten eval fixtures.
- **Days 21–30**: Publish `v0.2.0` with updated coverage report and quarterly catalog snapshot.

## Health Metrics to Track (Observed Baseline Only)

- Percentage of catalog records with verified upstream license and status (`verified_items / total_items`).
- CI pass rate on `main` and pull requests.
- Weekly link-health check classification counts (broken 4xx vs. temporary 429/403).
- Time to triage evidence-backed correction issues.
- Genuine forks, repeat contributors, and issue-reported install success.
