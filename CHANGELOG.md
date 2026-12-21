# Changelog

All notable changes to this repository will be documented in this file.
The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

## [1.0.0] - 2026-12-22

### Added
- **100% Verified Upstream Catalog (285/285)**: Completed independent upstream license and lifecycle audits across all 14 categories, flagging 11 newly archived/deprecated projects and correcting open-core/source-available license boundaries.
- **GitHub Pages & Polyglot CI (Node 24)**: Added `.github/workflows/docs.yml` (pinned `mkdocs>=1.6,<2` and `mkdocs-material>=9.7.7,<10` addressing CVE-2026-73295), upgraded `.github/workflows/quality.yml` to a polyglot matrix (Python 3.11/3.12, Node 22, Java 21 Maven, Go 1.22, Docker Compose config), and added monthly `.github/workflows/drift-monitor.yml`.
- **Example 10 (`examples/10-guardrail-firewall/`)**: Prompt-injection fencing, Unicode zero-width normalization, SSRF/path-traversal firewall, PII redaction, and SHA-256 payload-bound HITL approval with 6 adversarial unit tests.
- **Example 11 (`examples/11-otel-eval-ci-gate/`)**: OpenTelemetry GenAI (`gen_ai.provider.name`) JSONL span emitter with hard accuracy, p95 latency, and cost regression CI gates.
- **Example 12 (`examples/12-go-mcp-server/`)**: Go 1.22 stdlib-only MCP (`2025-11-25`) JSON-RPC 2.0 server with table-driven unit tests.
- **Hardware & Cost Estimator CLI (`scripts/estimate_stack.py`)**: GQA KV-cache memory sizing and self-hosted vs. API break-even calculator with unit tests (`scripts/test_estimate_stack.py`).
- **Reproducible Retrieval Benchmark (`benchmarks/eval_retrieval_bench.py`)**: Deterministic `--strict` benchmark comparing BM25 vs. Hybrid RRF (`k=60`) on Recall@3, MRR@3, and abstention precision/recall.
- **Contributor Onboarding & Branding**: Added `docs/contributing/good-first-issues.md` (10 scoped contributor issues), `assets/social-preview.png`, and an interactive Mermaid stack decision tree in `README.md`.

## [0.1.0-rc.1] - 2026-12-21

### Added
- Normalized machine-readable catalog across 14 categories (`data/catalog/*.json`), schema definitions (`data/schema/`), and curated resource index (`data/resources.json`).
- Private workbook importer (`scripts/import_workbook.py`), schema & integrity validator (`scripts/validate_catalog.py`), deterministic catalog/docs generator (`scripts/generate_catalog.py`), CSV/JSON exporter (`scripts/export_catalog.py`), coverage reporter (`scripts/report_coverage.py`), and rate-limited link health checker (`scripts/check_links.py`).
- Full documentation suite (`docs/`) covering all 14 catalog categories, 7 stack recipes, 11 architectural comparisons, 8 production system architectures, 12-week learning roadmap, 14 portfolio project specifications + 4 enterprise extensions, 40 interview questions, 12 hardware/cost profiles, and 32 curated resources.
- Seven flagship runnable examples (`examples/01-*` through `examples/07-*`), including six offline-tested Python examples and a Java 21 / Spring Boot REST agent API example.
- Automated CI workflows (`.github/workflows/`), issue/PR templates, MkDocs configuration, and launch materials (`launch/`).
