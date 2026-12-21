# Changelog

All notable changes to this repository will be documented in this file.
The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

## [0.1.0-rc.1] - 2026-12-21

### Added
- Normalized machine-readable catalog across 14 categories (`data/catalog/*.json`), schema definitions (`data/schema/`), and curated resource index (`data/resources.json`).
- Private workbook importer (`scripts/import_workbook.py`), schema & integrity validator (`scripts/validate_catalog.py`), deterministic catalog/docs generator (`scripts/generate_catalog.py`), CSV/JSON exporter (`scripts/export_catalog.py`), coverage reporter (`scripts/report_coverage.py`), and rate-limited link health checker (`scripts/check_links.py`).
- Full documentation suite (`docs/`) covering all 14 catalog categories, 7 stack recipes, 11 architectural comparisons, 8 production system architectures, 12-week learning roadmap, 14 portfolio project specifications + 4 enterprise extensions, 40 interview questions, 12 hardware/cost profiles, and 32 curated resources.
- Seven flagship runnable examples (`examples/01-*` through `examples/07-*`), including six offline-tested Python examples and a Java 21 / Spring Boot REST agent API example.
- Automated CI workflows (`.github/workflows/`), issue/PR templates, MkDocs configuration, and launch materials (`launch/`).
