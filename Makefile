PYTHON ?= python3

.PHONY: validate generate export coverage test check-links docs clean

validate:
	$(PYTHON) scripts/validate_catalog.py

generate:
	$(PYTHON) scripts/generate_catalog.py
	$(PYTHON) scripts/export_catalog.py

export:
	$(PYTHON) scripts/export_catalog.py

coverage:
	$(PYTHON) scripts/report_coverage.py

test:
	$(PYTHON) -m unittest discover -s tests -v

check-links:
	$(PYTHON) scripts/check_links.py --limit 25

docs:
	mkdocs build --strict

clean:
	rm -rf site .pytest_cache __pycache__
