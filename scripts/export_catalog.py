#!/usr/bin/env python3
"""Deterministically export catalog-index.json and catalog.csv from data/catalog/*.json."""
from __future__ import annotations

import csv
import json
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CATALOG_DIR = ROOT / "data" / "catalog"
INDEX_PATH = ROOT / "data" / "catalog-index.json"
CSV_PATH = ROOT / "data" / "catalog.csv"
DOCS_DOWNLOADS_DIR = ROOT / "docs" / "downloads"

CSV_COLUMNS = [
    "id", "name", "category", "subcategories", "summary", "best_for",
    "languages", "license", "license_status", "openness", "difficulty",
    "local_support", "hosting", "status", "verified_at", "project_url",
    "repository_url", "tags",
]


def export_all() -> tuple[int, int]:
    categories = []
    all_items = []
    verified_total = 0

    for path in sorted(CATALOG_DIR.glob("*.json")):
        data = json.loads(path.read_text(encoding="utf-8"))
        items = sorted(data["items"], key=lambda x: x["id"])
        verified_count = sum(1 for i in items if i.get("verified_at"))
        verified_total += verified_count
        categories.append({
            "category_id": data["category_id"],
            "category_name": data["category_name"],
            "total_items": len(items),
            "verified_items": verified_count,
            "pending_items": len(items) - verified_count,
            "doc_path": f"docs/catalog/{data['category_id']}.md",
        })
        all_items.extend(items)

    index_payload = {
        "schema_version": "1.0.0",
        "total_categories": len(categories),
        "total_items": len(all_items),
        "verified_items": verified_total,
        "pending_items": len(all_items) - verified_total,
        "categories": categories,
    }
    INDEX_PATH.write_text(json.dumps(index_payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    with CSV_PATH.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=CSV_COLUMNS)
        writer.writeheader()
        for item in sorted(all_items, key=lambda x: (x["category"], x["id"])):
            writer.writerow({
                "id": item["id"],
                "name": item["name"],
                "category": item["category"],
                "subcategories": "; ".join(item.get("subcategories") or []),
                "summary": item["summary"],
                "best_for": item["best_for"],
                "languages": "; ".join(item.get("languages") or []),
                "license": item["license"],
                "license_status": item["license_status"],
                "openness": item["openness"],
                "difficulty": item["difficulty"],
                "local_support": item["local_support"],
                "hosting": item["hosting"],
                "status": item["status"],
                "verified_at": item.get("verified_at") or "",
                "project_url": item["project_url"],
                "repository_url": item.get("repository_url") or "",
                "tags": "; ".join(item.get("tags") or []),
            })

    DOCS_DOWNLOADS_DIR.mkdir(parents=True, exist_ok=True)
    shutil.copy2(INDEX_PATH, DOCS_DOWNLOADS_DIR / "catalog-index.json")
    shutil.copy2(CSV_PATH, DOCS_DOWNLOADS_DIR / "catalog.csv")
    return len(all_items), verified_total


def main() -> int:
    total, verified = export_all()
    print(f"Exported {total} catalog items ({verified} verified, {total - verified} pending) to JSON index and CSV.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
