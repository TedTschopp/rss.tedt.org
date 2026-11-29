"""Read the RSS and Atom inputs used by both aggregate feeds."""

from datetime import datetime, timedelta, timezone
from email.utils import parsedate_to_datetime
from xml.etree import ElementTree as ET

from dateutil import parser as date_parser

ATOM = "{http://www.w3.org/2005/Atom}"


def parse_feed_date(value: str) -> datetime | None:
    if not value:
        return None
    try:
        date = parsedate_to_datetime(value)
    except (ValueError, TypeError, OverflowError):
        try:
            date = date_parser.parse(value)
        except (ValueError, TypeError, OverflowError):
            return None
    if date.tzinfo is None:
        date = date.replace(tzinfo=timezone.utc)
    return date


def _atom_item(node: ET.Element) -> dict:
    link = next(
        (el.get("href") for el in node.findall(ATOM + "link")
         if el.get("href") and el.get("rel", "alternate") == "alternate"),
        "",
    )
    return {
        "title": node.findtext(ATOM + "title", ""),
        "url": link or node.findtext(ATOM + "id", ""),
        "summary": node.findtext(ATOM + "summary") or node.findtext(ATOM + "content", ""),
        "published": node.findtext(ATOM + "published") or node.findtext(ATOM + "updated", ""),
        "author": node.findtext(ATOM + "author/" + ATOM + "name", ""),
        "categories": [],
        "raw_type": "atom",
    }


def _rss_item(node: ET.Element) -> dict:
    return {
        "title": node.findtext("title", ""),
        "url": node.findtext("link", ""),
        "summary": node.findtext("description") or node.findtext("summary", ""),
        "published": node.findtext("pubDate") or node.findtext("published", ""),
        "author": node.findtext("author", ""),
        "categories": [el.text for el in node.findall("category") if el.text],
        "raw_type": "rss",
    }


def parse_feed_items(xml: str | bytes) -> list[dict]:
    root = ET.fromstring(xml)
    if root.tag == ATOM + "feed":
        items = (_atom_item(node) for node in root.findall(ATOM + "entry"))
    else:
        items = (_rss_item(node) for node in root.findall(".//item"))

    # Some publishers use year 9999 as a placeholder. Allow clock skew but
    # keep scheduled articles from outranking published stories indefinitely.
    cutoff = datetime.now(timezone.utc) + timedelta(days=1)
    result = []
    for item in items:
        published = parse_feed_date(item["published"])
        if published is None or published <= cutoff:
            result.append(item)
    return result
