#!/usr/bin/env python3
"""Concurrent, rate-limited external link health checker for catalog and resource URLs."""
from __future__ import annotations

import argparse
import concurrent.futures
import json
import time
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CATALOG_DIR = ROOT / "data" / "catalog"
RESOURCES_PATH = ROOT / "data" / "resources.json"


def check_url(url: str, timeout: float = 6.0, delay: float = 0.0) -> dict:
    if delay > 0:
        time.sleep(delay)
    req = urllib.request.Request(
        url,
        method="HEAD",
        headers={"User-Agent": "awesome-ai-agent-engineering-link-check/0.1"},
    )
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            final_url = resp.geturl()
            return {
                "url": url,
                "final_url": final_url,
                "redirected": final_url.rstrip("/") != url.rstrip("/"),
                "status": resp.status,
                "classification": "ok",
            }
    except urllib.error.HTTPError as exc:
        if exc.code == 405:
            try:
                req_get = urllib.request.Request(
                    url, headers={"User-Agent": "awesome-ai-agent-engineering-link-check/0.1"}
                )
                with urllib.request.urlopen(req_get, timeout=timeout) as resp:
                    final_url = resp.geturl()
                    return {
                        "url": url,
                        "final_url": final_url,
                        "redirected": final_url.rstrip("/") != url.rstrip("/"),
                        "status": resp.status,
                        "classification": "ok",
                    }
            except urllib.error.HTTPError as exc2:
                exc = exc2
            except Exception as exc2:
                return {"url": url, "status": None, "classification": "network_error", "error": str(exc2)}
        if exc.code == 429:
            cls = "rate_limited_429"
        elif exc.code == 403:
            cls = "blocked_403"
        elif exc.code in (404, 410):
            cls = "broken_4xx"
        elif 500 <= exc.code < 600:
            cls = "server_5xx"
        else:
            cls = f"http_{exc.code}"
        return {"url": url, "status": exc.code, "classification": cls}
    except TimeoutError:
        return {"url": url, "status": None, "classification": "timeout"}
    except Exception as exc:
        return {"url": url, "status": None, "classification": "network_error", "error": str(exc)}


def collect_urls() -> list[str]:
    urls: set[str] = set()
    for path in sorted(CATALOG_DIR.glob("*.json")):
        data = json.loads(path.read_text(encoding="utf-8"))
        for item in data.get("items", []):
            for key in ("project_url", "repository_url", "documentation_url"):
                if item.get(key):
                    urls.add(item[key])
    if RESOURCES_PATH.exists():
        res = json.loads(RESOURCES_PATH.read_text(encoding="utf-8"))
        for r in res.get("resources", []):
            if r.get("url"):
                urls.add(r["url"])
    return sorted(urls)


def main() -> int:
    parser = argparse.ArgumentParser(description="Check external URLs concurrently with rate limiting.")
    parser.add_argument("--limit", type=int, default=0, help="Max URLs to check (0 = all)")
    parser.add_argument("--delay", type=float, default=0.05, help="Per-request delay in seconds")
    parser.add_argument("--workers", type=int, default=16, help="Concurrent worker threads")
    parser.add_argument("--output", type=Path, default=None, help="Optional JSON report path")
    args = parser.parse_args()

    urls = collect_urls()
    if args.limit > 0:
        urls = urls[: args.limit]

    with concurrent.futures.ThreadPoolExecutor(max_workers=max(1, args.workers)) as pool:
        results = list(pool.map(lambda u: check_url(u, delay=args.delay), urls))

    summary: dict[str, int] = {}
    for r in results:
        summary[r["classification"]] = summary.get(r["classification"], 0) + 1

    report = {"checked": len(results), "summary": summary, "results": results}
    if args.output:
        args.output.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(summary, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
