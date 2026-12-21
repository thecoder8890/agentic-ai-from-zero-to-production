#!/usr/bin/env python3
"""Validate catalog JSON files, resources, cross-references, and repo hygiene."""
from __future__ import annotations

import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CATALOG_DIR = ROOT / "data" / "catalog"
RESOURCES_PATH = ROOT / "data" / "resources.json"

VALID_LICENSE_STATUS = {"verified", "uncertain", "restricted", "not_applicable"}
VALID_OPENNESS = {"open_source", "open_weight", "source_available", "open_core", "proprietary", "unclear", "not_applicable"}
VALID_DIFFICULTY = {"beginner", "intermediate", "advanced", "unknown"}
VALID_LOCAL = {"yes", "no", "partial", "unknown", "not_applicable"}
VALID_HOSTING = {"local", "self_hosted", "hosted_service", "hybrid", "unknown"}
VALID_STATUS = {"active", "archived", "deprecated", "renamed", "merged", "unknown"}
ISO_DATE_RE = re.compile(r"^[0-9]{4}-[0-9]{2}-[0-9]{2}$")
SLUG_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
URL_RE = re.compile(r"^https?://\S+$")

REQUIRED_ITEM_FIELDS = [
    "id", "name", "category", "subcategories", "summary", "best_for",
    "tradeoffs", "languages", "project_url", "repository_url",
    "documentation_url", "license", "license_url", "license_status",
    "openness", "difficulty", "local_support", "hosting",
    "requirements", "status", "verified_at", "sources",
    "related_ids", "verification_notes", "tags",
]


def validate_catalog() -> list[str]:
    errors: list[str] = []
    if not CATALOG_DIR.exists():
        return ["Missing data/catalog directory"]

    files = sorted(CATALOG_DIR.glob("*.json"))
    if len(files) != 14:
        errors.append(f"Expected 14 category JSON files, found {len(files)}")

    seen_ids: dict[str, str] = {}
    all_items: list[tuple[str, dict]] = []

    for path in files:
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            errors.append(f"{path.name}: invalid JSON ({exc})")
            continue

        expected_cat = path.stem
        if data.get("category_id") != expected_cat:
            errors.append(f"{path.name}: category_id {data.get('category_id')!r} != {expected_cat!r}")

        items = data.get("items")
        if not isinstance(items, list) or not items:
            errors.append(f"{path.name}: items must be a non-empty list")
            continue

        for idx, item in enumerate(items):
            loc = f"{path.name}[{idx}]({item.get('id', '?')})"
            for field in REQUIRED_ITEM_FIELDS:
                if field not in item:
                    errors.append(f"{loc}: missing required field {field!r}")

            item_id = item.get("id", "")
            if not isinstance(item_id, str) or not SLUG_RE.match(item_id):
                errors.append(f"{loc}: invalid id slug {item_id!r}")
            elif item_id in seen_ids:
                errors.append(f"{loc}: duplicate id {item_id!r} (already in {seen_ids[item_id]})")
            else:
                seen_ids[item_id] = path.name

            if item.get("category") != expected_cat:
                errors.append(f"{loc}: category mismatch {item.get('category')!r} != {expected_cat!r}")

            if item.get("license_status") not in VALID_LICENSE_STATUS:
                errors.append(f"{loc}: invalid license_status {item.get('license_status')!r}")
            if item.get("openness") not in VALID_OPENNESS:
                errors.append(f"{loc}: invalid openness {item.get('openness')!r}")
            if item.get("difficulty") not in VALID_DIFFICULTY:
                errors.append(f"{loc}: invalid difficulty {item.get('difficulty')!r}")
            if item.get("local_support") not in VALID_LOCAL:
                errors.append(f"{loc}: invalid local_support {item.get('local_support')!r}")
            if item.get("hosting") not in VALID_HOSTING:
                errors.append(f"{loc}: invalid hosting {item.get('hosting')!r}")
            if item.get("status") not in VALID_STATUS:
                errors.append(f"{loc}: invalid status {item.get('status')!r}")

            proj_url = item.get("project_url", "")
            if not isinstance(proj_url, str) or not URL_RE.match(proj_url):
                errors.append(f"{loc}: invalid project_url {proj_url!r}")

            verified_at = item.get("verified_at")
            if verified_at is not None:
                if not isinstance(verified_at, str) or not ISO_DATE_RE.match(verified_at):
                    errors.append(f"{loc}: invalid verified_at {verified_at!r}")
                if not item.get("sources"):
                    errors.append(f"{loc}: verified item must cite at least one source")
            for s in item.get("sources", []):
                if not URL_RE.match(s.get("url", "")) or not ISO_DATE_RE.match(s.get("checked_at", "")):
                    errors.append(f"{loc}: invalid source entry {s!r}")

            all_items.append((loc, item))

    for loc, item in all_items:
        for rel_id in item.get("related_ids", []):
            if rel_id not in seen_ids:
                errors.append(f"{loc}: broken related_id {rel_id!r}")
            if rel_id == item.get("id"):
                errors.append(f"{loc}: self-referential related_id {rel_id!r}")

    if not RESOURCES_PATH.exists():
        errors.append("Missing data/resources.json")
    else:
        res_data = json.loads(RESOURCES_PATH.read_text(encoding="utf-8"))
        res_ids = set()
        for r in res_data.get("resources", []):
            rid = r.get("id", "")
            if not SLUG_RE.match(rid) or rid in res_ids:
                errors.append(f"resources.json: invalid or duplicate id {rid!r}")
            res_ids.add(rid)
            if not URL_RE.match(r.get("url", "")):
                errors.append(f"resources.json({rid}): invalid url {r.get('url')!r}")

    if (ROOT / ".git").exists():
        proc = subprocess.run(
            ["git", "ls-files"], cwd=ROOT, capture_output=True, text=True, check=False
        )
        for tracked in proc.stdout.splitlines():
            if tracked.endswith((".xlsx", ".xls", ".xlsm")) or tracked.startswith(".private/"):
                errors.append(f"Forbidden private/workbook file tracked in Git: {tracked}")

    return errors


def main() -> int:
    errors = validate_catalog()
    if errors:
        print(f"VALIDATION FAILED ({len(errors)} error(s)):", file=sys.stderr)
        for err in errors[:50]:
            print(f"  - {err}", file=sys.stderr)
        return 1
    print("Catalog validation passed with 0 errors.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
