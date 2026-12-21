#!/usr/bin/env python3
"""Print per-category coverage reconciliation from private ledger and public catalog."""
from __future__ import annotations

import json
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LEDGER_PATH = ROOT / ".private" / "coverage_ledger.json"
CATALOG_DIR = ROOT / "data" / "catalog"


def main() -> int:
    if not LEDGER_PATH.exists():
        print("No .private/coverage_ledger.json found. Run scripts/import_workbook.py first.")
        return 1

    ledger = json.loads(LEDGER_PATH.read_text(encoding="utf-8"))
    by_sheet: dict[str, dict[str, int]] = defaultdict(lambda: defaultdict(int))
    for row in ledger:
        s = row["source_sheet"]
        by_sheet[s]["source_rows"] += 1
        by_sheet[s][row["disposition"]] += 1

    print(f"{'Sheet':30s} | {'Src':>3s} | {'Ver':>3s} | {'Pend':>4s} | {'Mrg':>3s} | {'Adapt':>5s} | {'Excl':>4s}")
    print("-" * 70)
    totals = defaultdict(int)
    for sheet, c in by_sheet.items():
        src = c["source_rows"]
        ver = c["verified"]
        pend = c["pending_verification"] + c["proposed_import"]
        mrg = c["merged_duplicate"]
        adapt = c["adapted_original"]
        excl = c["excluded"]
        print(f"{sheet:30s} | {src:3d} | {ver:3d} | {pend:4d} | {mrg:3d} | {adapt:5d} | {excl:4d}")
        for k, v in [("src", src), ("ver", ver), ("pend", pend), ("mrg", mrg), ("adapt", adapt), ("excl", excl)]:
            totals[k] += v
    print("-" * 70)
    print(
        f"{'TOTAL':30s} | {totals['src']:3d} | {totals['ver']:3d} | "
        f"{totals['pend']:4d} | {totals['mrg']:3d} | {totals['adapt']:5d} | {totals['excl']:4d}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
