# Contributing to Awesome AI Agent Engineering

Contributions that improve technical accuracy, add tested runnable examples, or clarify real-world engineering trade-offs are welcome.

## What You Can Contribute

1. **Catalog additions** — open-source or open-weight tools and model families with official upstream URLs, verified licenses, and clear engineering use cases.
2. **Evidence-backed corrections** — license updates, renamed/archived repositories, corrected URLs, or updated compatibility notes.
3. **Documentation & guides** — clearer architecture diagrams, failure modes, decision criteria, or interview explanations.
4. **Runnable examples** — small, focused, offline-testable code examples with pinned dependencies and unit tests.

## Inclusion & Exclusion Policy

- **Include**: Actively useful open-source tools, open-weight models, standards/protocols, or developer infrastructure directly relevant to building, evaluating, securing, or deploying AI agents.
- **Exclude**: Closed-source SaaS landing pages with no open-source core, thin prompt wrappers, unmaintained forks without distinct capabilities, promotional submissions without verifiable upstream docs, or copied third-party prose.
- **No duplicates**: Before adding an entry, check `data/catalog-index.json`. If a tool spans multiple layers, place it in its primary category and link via `related_ids`.

## Required Fields for New Catalog Entries

Every catalog PR must include:

- Canonical `id` (lowercase kebab-case slug) and official `name`
- Official `project_url` and `repository_url` (or official model card URL)
- Verified `license` (SPDX identifier or exact custom license name), `license_url`, and `openness` classification
- Original, neutral `summary`, `best_for`, and `tradeoffs` (never copied from third-party lists or marketing copy)
- `verified_at` ISO date (`YYYY-MM-DD`) and `sources` array citing official pages

## Local Validation Workflow

Run these checks before opening a pull request:

```bash
python3 scripts/validate_catalog.py
python3 scripts/generate_catalog.py
python3 scripts/export_catalog.py
python3 -m unittest discover -s tests -v
```

If `make` is installed:

```bash
make validate
make generate
make test
```

Ensure `git diff` is clean after running `generate_catalog.py` — CI fails if generated Markdown or CSV/JSON exports are out of sync with `data/catalog/*.json`.
