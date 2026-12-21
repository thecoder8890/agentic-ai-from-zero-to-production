#!/usr/bin/env python3
"""Private workbook importer and coverage ledger builder."""
from __future__ import annotations

import argparse
import json
import re
import sys
from collections import defaultdict
from datetime import date
from pathlib import Path

try:
    import openpyxl
except ImportError as exc:  # pragma: no cover
    raise SystemExit("openpyxl is required to run import_workbook.py") from exc

ROOT = Path(__file__).resolve().parent.parent
PRIVATE_DIR = ROOT / ".private"
CATALOG_DIR = ROOT / "data" / "catalog"

BASELINE_COUNTS = {
    "01 Agent Frameworks": 32,
    "02 Coding and CUA Agents": 22,
    "03 Inference and Serving": 19,
    "04 Open Weight Models": 25,
    "05 Vector and Retrieval": 19,
    "06 RAG and Data Pipeline": 22,
    "07 Memory and Context": 12,
    "08 Tools MCP and Sandbox": 19,
    "09 Observability and Evals": 20,
    "10 Guardrails and Security": 20,
    "11 Fine-tuning and RL": 20,
    "12 Agent UI and Low-Code": 16,
    "13 Voice and Multimodal": 19,
    "14 Deploy and Infra": 22,
    "15 Stack Recipes": 7,
    "16 Learning Roadmap": 12,
    "17 Project Ideas": 14,
    "18 Interview Prep": 40,
    "19 Hardware and Cost": 12,
    "20 Resources and Community": 32,
}

SHEET_TO_CATEGORY = {
    "01 Agent Frameworks": "01-agent-frameworks",
    "02 Coding and CUA Agents": "02-coding-and-cua-agents",
    "03 Inference and Serving": "03-inference-and-serving",
    "04 Open Weight Models": "04-open-weight-models",
    "05 Vector and Retrieval": "05-vector-and-retrieval",
    "06 RAG and Data Pipeline": "06-rag-and-data-pipelines",
    "07 Memory and Context": "07-memory-and-context",
    "08 Tools MCP and Sandbox": "08-tools-mcp-and-sandboxes",
    "09 Observability and Evals": "09-observability-and-evaluation",
    "10 Guardrails and Security": "10-guardrails-and-security",
    "11 Fine-tuning and RL": "11-fine-tuning-and-rl",
    "12 Agent UI and Low-Code": "12-agent-ui-and-low-code",
    "13 Voice and Multimodal": "13-voice-and-multimodal",
    "14 Deploy and Infra": "14-deployment-and-infrastructure",
}

HEADER_MARKERS = {"Tool", "Model Family", "Stack", "Week", "Project", "Question", "Setup", "Resource"}


def slugify(value: str) -> str:
    slug = re.sub(r"[^a-z0-9]+", "-", value.lower().strip()).strip("-")
    return re.sub(r"-{2,}", "-", slug)


def detect_header_row(ws) -> tuple[int, list[str]]:
    for r in range(1, min(15, ws.max_row + 1)):
        vals = [
            str(ws.cell(r, c).value).strip() if ws.cell(r, c).value is not None else ""
            for c in range(1, ws.max_column + 1)
        ]
        non_empty = [v for v in vals if v]
        if len(non_empty) >= 3 and any(v in HEADER_MARKERS for v in non_empty):
            return r, vals
    raise ValueError(f"Could not detect header row in sheet {ws.title!r}")


def extract_workbook(workbook_path: Path) -> dict:
    wb = openpyxl.load_workbook(workbook_path, data_only=True)
    result = {
        "source_file": workbook_path.name,
        "extracted_at": date.today().isoformat(),
        "sheets": {},
        "deviations": [],
        "duplicate_urls": {},
        "duplicate_names": {},
    }
    url_map: dict[str, list[dict]] = defaultdict(list)
    name_map: dict[str, list[dict]] = defaultdict(list)

    for sheet_name in wb.sheetnames:
        if sheet_name == "Start Here":
            continue
        ws = wb[sheet_name]
        header_row, headers = detect_header_row(ws)
        rows = []
        for r in range(header_row + 1, ws.max_row + 1):
            rec = {"_row": r}
            has_data = False
            for c, h in enumerate(headers, start=1):
                if not h:
                    continue
                cell = ws.cell(r, c)
                val = str(cell.value).strip() if cell.value is not None else ""
                if val:
                    has_data = True
                rec[h] = val
                if cell.hyperlink and cell.hyperlink.target:
                    rec[f"{h}_hyperlink"] = cell.hyperlink.target.strip()
            if has_data:
                rows.append(rec)
                if sheet_name in SHEET_TO_CATEGORY:
                    url = (rec.get("Link_hyperlink") or rec.get("Link") or "").lower().rstrip("/")
                    name = (rec.get("Tool") or rec.get("Model Family") or "").strip()
                    if url:
                        url_map[url].append({"sheet": sheet_name, "row": r, "name": name})
                    if name:
                        name_map[name.lower()].append({"sheet": sheet_name, "row": r, "name": name})
        expected = BASELINE_COUNTS.get(sheet_name)
        if expected is not None and len(rows) != expected:
            result["deviations"].append(
                {"sheet": sheet_name, "expected": expected, "actual": len(rows)}
            )
        result["sheets"][sheet_name] = {
            "header_row": header_row,
            "headers": [h for h in headers if h],
            "count": len(rows),
            "rows": rows,
        }

    result["duplicate_urls"] = {k: v for k, v in url_map.items() if len(v) > 1}
    result["duplicate_names"] = {k: v for k, v in name_map.items() if len(v) > 1}
    return result


def load_existing_catalog_index() -> dict[str, dict]:
    existing: dict[str, dict] = {}
    if not CATALOG_DIR.exists():
        return existing
    for path in sorted(CATALOG_DIR.glob("*.json")):
        data = json.loads(path.read_text(encoding="utf-8"))
        for item in data.get("items", []):
            existing[item["id"]] = item
    return existing


def build_coverage_ledger(extraction: dict) -> list[dict]:
    existing = load_existing_catalog_index()
    merged_overrides = {
        ("01 Agent Frameworks", "Letta"): ("letta", "Merged into 07-memory-and-context (cross-linked via related_ids)"),
        ("08 Tools MCP and Sandbox", "Docker"): ("docker", "Merged into 14-deployment-and-infrastructure (cross-linked via related_ids)"),
    }
    ledger = []
    for sheet_name, sheet_data in extraction["sheets"].items():
        is_catalog = sheet_name in SHEET_TO_CATEGORY
        for row in sheet_data["rows"]:
            rnum = row["_row"]
            if is_catalog:
                raw_name = row.get("Tool") or row.get("Model Family") or f"row-{rnum}"
                key = (sheet_name, raw_name)
                if key in merged_overrides:
                    cid, reason = merged_overrides[key]
                    ledger.append({
                        "source_sheet": sheet_name,
                        "source_row": rnum,
                        "source_label": raw_name,
                        "canonical_id": cid,
                        "bucket": "catalog",
                        "disposition": "merged_duplicate",
                        "status": "merged",
                        "reason": reason,
                    })
                    continue
                cid = slugify(raw_name)
                cat_slug = SHEET_TO_CATEGORY[sheet_name]
                item = existing.get(cid)
                if item and item.get("verified_at"):
                    status = "verified"
                    disp = "verified"
                    reason = f"Independently verified on {item['verified_at']}"
                elif item:
                    status = "pending_verification"
                    disp = "pending_verification"
                    reason = item.get("verification_notes") or "Normalized in catalog; awaiting upstream verification"
                else:
                    status = "pending_verification"
                    disp = "proposed_import"
                    reason = f"Proposed for {cat_slug}; review before committing to public catalog"
                ledger.append({
                    "source_sheet": sheet_name,
                    "source_row": rnum,
                    "source_label": raw_name,
                    "canonical_id": cid,
                    "bucket": "catalog",
                    "disposition": disp,
                    "status": status,
                    "reason": reason,
                })
            else:
                label = (
                    row.get("Stack")
                    or row.get("Week")
                    or row.get("Project")
                    or row.get("Question")
                    or row.get("Setup")
                    or row.get("Resource")
                    or f"row-{rnum}"
                )
                prefix = slugify(sheet_name.split(" ", 1)[0])
                cid = f"{prefix}-{slugify(label)[:50]}"
                ledger.append({
                    "source_sheet": sheet_name,
                    "source_row": rnum,
                    "source_label": label,
                    "canonical_id": cid,
                    "bucket": "guide_or_resource",
                    "disposition": "adapted_original",
                    "status": "adapted",
                    "reason": f"Independently authored original content covering {sheet_name}",
                })
    return ledger


def main() -> int:
    parser = argparse.ArgumentParser(description="Import local workbook into private coverage ledger.")
    parser.add_argument("workbook", type=Path, help="Path to local .xlsx workbook (kept private/untracked)")
    args = parser.parse_args()

    if not args.workbook.exists():
        print(f"ERROR: Workbook not found: {args.workbook}", file=sys.stderr)
        return 1

    PRIVATE_DIR.mkdir(parents=True, exist_ok=True)
    extraction = extract_workbook(args.workbook)
    ledger = build_coverage_ledger(extraction)

    (PRIVATE_DIR / "raw_extraction.json").write_text(
        json.dumps(extraction, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )
    (PRIVATE_DIR / "coverage_ledger.json").write_text(
        json.dumps(ledger, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )

    total = len(ledger)
    cat_total = sum(1 for r in ledger if r["bucket"] == "catalog")
    guide_total = sum(1 for r in ledger if r["bucket"] != "catalog")
    print(f"Extracted {total} source rows ({cat_total} catalog, {guide_total} guides/resources).")
    print(f"Deviations from baseline: {len(extraction['deviations'])}")
    print(f"Duplicate URLs detected: {len(extraction['duplicate_urls'])}")
    print(f"Duplicate names detected: {len(extraction['duplicate_names'])}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
