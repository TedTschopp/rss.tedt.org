"""Evaluate one public feed item without ingestion, cache writes, or publication.

Offline by default. Live mode requires an already-approved personal test key and
an explicit --personal-test-key flag. Never use production or work credentials.
"""
import argparse
import json
import os
from pathlib import Path
import time
from urllib.parse import urlsplit

import requests

from pipeline.llm_client import OpenAIAPIClient


def probe_item(item: dict, client: OpenAIAPIClient) -> dict:
    title = str(item.get("title") or "").strip()
    summary = str(item.get("summary") or "").strip()
    url = str(item.get("url") or item.get("canonical_url") or "").strip()
    if not title or urlsplit(url).scheme not in {"https", "http"}:
        raise ValueError("Supply one public feed item with title, summary, and HTTP(S) URL")
    article = str(item.get("article") or "")[:12000]
    relevance_rubric = Path("Docs/reference/ai-relevance-rubric.md").read_text()
    importance_rubric = Path("Docs/reference/business-and-technical-importance-rubric.md").read_text()
    tasks = {
        "summary": lambda: client.summarize(title, summary),
        "ai_relevance": lambda: client.check_ai_relevance(title, summary, relevance_rubric, article=article),
        "importance": lambda: client.grade_importance(title, summary, importance_rubric, article=article),
        "output_cleanup": lambda: client.rewrite_output_cleanup(title, summary, article[:5000] or summary),
    }
    rows = []
    for kind, call in tasks.items():
        started = time.perf_counter()
        try:
            result = call()  # Four calls maximum, no retries, all for the same item.
        except (requests.RequestException, ValueError) as exc:
            # Preserve already-billed successes and identify the attempt that stopped the
            # probe. A failed or unparsable response can be billable without usage data.
            response = getattr(exc, "response", None)
            rows.append({
                "kind": kind, "model": client.default_chat_model, "status": "error",
                "error": type(exc).__name__,
                "status_code": getattr(response, "status_code", None),
                "latency_ms": int((time.perf_counter() - started) * 1000),
                "usage": None, "standard_cost_estimate_usd": None,
            })
            break
        usage = result.get("usage") or {}
        prompt = usage.get("prompt_tokens")
        cached = int((usage.get("prompt_tokens_details") or {}).get("cached_tokens") or 0)
        output = usage.get("completion_tokens")
        estimate = None
        if isinstance(prompt, int) and isinstance(output, int):
            estimate = ((prompt - cached) * 0.10 + cached * 0.01 + output * 0.50) / 1_000_000
        rows.append({
            "kind": kind, "model": result["model"], "status": "ok", "latency_ms": result["latency_ms"],
            "usage": usage,
            "standard_cost_estimate_usd": estimate,
            "output": {key: value for key, value in result.items() if key not in {"usage", "model", "latency_ms", "input_hash"}},
        })
    return {"source_url": url, "item_count": 1, "status": rows[-1]["status"], "attempted_calls": len(rows),
            "quality": "Human review required; valid JSON alone is not a quality score",
            "latency": "Successful calls: HTTP time. Failed attempt: elapsed local time including preparation. Not a production-throughput estimate",
            "cost": "Estimate at 2026-12-19 Standard Luna rates; cache-write premiums, processing tiers, regional premiums and failed calls are excluded",
            "calls": rows}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--item", type=Path, required=True, help="JSON object for exactly one public feed item")
    parser.add_argument("--live", action="store_true", help="Send at most four requests using the same public item")
    parser.add_argument("--personal-test-key", action="store_true", help="Attest OPENAI_API_KEY is an approved personal test key")
    args = parser.parse_args()
    item = json.loads(args.item.read_text())
    if not isinstance(item, dict):
        parser.error("--item must contain one JSON object")
    if not args.live:
        print(json.dumps({"mode": "offline", "item_count": 1, "would_call": ["summary", "ai_relevance", "importance", "output_cleanup"],
                          "network_requests": 0, "next": "Run tests/test_openai_migration.py for mocked CLI and wire validation"}, indent=2))
        return 0
    if not args.personal_test_key or not os.environ.get("OPENAI_API_KEY"):
        parser.error("Live probe requires an approved personal OPENAI_API_KEY and --personal-test-key")
    # Deliberately bypass from_env: no workload identity, custom base URLs or alternate credentials.
    client = OpenAIAPIClient(api_key=os.environ["OPENAI_API_KEY"])
    result = probe_item(item, client)
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 1 if result["status"] == "error" else 0


if __name__ == "__main__":
    raise SystemExit(main())
