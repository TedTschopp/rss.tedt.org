"""Read a public Feedly stream for the same publisher feed after a fetch failure."""

from collections.abc import Callable
from datetime import datetime, timedelta, timezone
from zoneinfo import ZoneInfo

import requests


def get_feed_response(
    fetch_publisher: Callable[[], requests.Response], url: str, timeout: int, allow_feedly: bool
) -> tuple[requests.Response, str]:
    """Return a response and, when using syndication, the publisher's original error."""
    if not allow_feedly:
        return fetch_publisher(), ""
    try:
        response = fetch_publisher()
    except (requests.Timeout, requests.ConnectionError) as exc:
        primary_error = str(exc) or type(exc).__name__
    else:
        if response.status_code not in {403, 408} and response.status_code < 500:
            return response, ""
        primary_error = f"HTTP {response.status_code}"

    # Use a new request. Publisher cookies and conditional headers belong to the publisher.
    try:
        response = requests.get(
            "https://cloud.feedly.com/v3/streams/contents",
            params={"streamId": f"feed/{url}", "count": 20},
            headers={"Accept": "application/json", "User-Agent": "rss.tedt.org/1.0 (+https://rss.tedt.org)"},
            timeout=timeout,
        )
    except requests.RequestException as exc:
        raise requests.RequestException(f"Publisher: {primary_error}. Feedly: {exc}") from exc
    return response, primary_error


def parse_feedly_items(payload: dict, url: str, publication_timezone: str = "UTC") -> list[dict]:
    stream_id = f"feed/{url}"
    if payload.get("id") != stream_id:
        raise ValueError("Feedly returned a different publisher stream")
    cutoff = datetime.now(timezone.utc) + timedelta(days=1)
    publication_zone = ZoneInfo(publication_timezone)
    items = []
    for entry in payload.get("items", []):
        if (entry.get("origin") or {}).get("streamId") != stream_id:
            continue
        # Store the publisher's article URL and original publication date.
        links = entry.get("alternate") or entry.get("canonical") or []
        url_value = next((link["href"] for link in links
                          if str(link.get("href", "")).startswith(("https://", "http://"))), "")
        if not url_value or not entry.get("title"):
            continue
        try:
            date = datetime.fromtimestamp(entry["published"] / 1000, timezone.utc)
        except (KeyError, TypeError, ValueError, OSError, OverflowError):
            continue
        if date > cutoff:
            continue
        items.append({
            "title": entry["title"], "url": url_value,
            "summary": (entry.get("summary") or {}).get("content") or "",
            "published": date.astimezone(publication_zone).isoformat(), "author": entry.get("author") or "",
            "categories": [], "raw_type": "rss",
        })
    if not items:
        raise ValueError("Feedly returned no dated articles for the requested publisher feed")
    return items
