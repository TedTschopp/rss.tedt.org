import unittest
import tempfile
from unittest.mock import Mock, patch

import requests

from pipeline.ingest import run_ingestion
from scripts.enhanced_scraper import fetch_rss
from scripts.feed_parser import parse_feed_date, parse_feed_items
from scripts.feed_syndication import parse_feedly_items


RSS_BODY = """<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0">
  <channel>
    <title>Example Feed</title>
    <item>
      <title>Example Item</title>
      <link>https://example.com/item</link>
      <description>Example summary</description>
      <pubDate>Mon, 11 May 2026 00:00:00 GMT</pubDate>
    </item>
  </channel>
</rss>
"""


class FakeResponse:
    def __init__(self, status_code, text="", content_type="application/rss+xml"):
        self.status_code = status_code
        self.text = text
        self.headers = {"content-type": content_type}

    def raise_for_status(self):
        if self.status_code >= 400:
            raise RuntimeError(f"HTTP {self.status_code}")


class CookiePreflightSession:
    def __init__(self):
        self.headers = {}
        self.get_calls = 0
        self.head_called = False

    def get(self, url, timeout=None, headers=None):
        self.get_calls += 1
        if self.get_calls == 1:
            return FakeResponse(403, "Forbidden", "text/html")
        return FakeResponse(200, RSS_BODY)

    def head(self, url, timeout=None, headers=None, allow_redirects=False):
        self.head_called = allow_redirects
        return FakeResponse(200, "", "application/rss+xml")


class IngestTests(unittest.TestCase):
    def test_syndication_preserves_the_source_and_retries_the_publisher_with_its_own_etag(self):
        url = "https://example.com/feed"
        stream = "feed/" + url
        article = {"origin": {"streamId": stream}, "title": "Original story",
                   "alternate": [{"href": "https://example.com/story"}], "published": 1740000000000}
        feedly = Mock(status_code=200, headers={"ETag": "index-etag", "content-type": "application/json"})
        feedly.json.return_value = {"id": stream, "items": [article]}
        publisher_unchanged = FakeResponse(304)
        source = {"id": "publisher", "name": "Publisher", "type": "rss", "url": url, "feedly_fallback": True}
        with tempfile.TemporaryDirectory() as tmp, patch("scripts.feed_syndication.requests.get", return_value=feedly) as index:
            with patch("pipeline.ingest._get_source_response", side_effect=[FakeResponse(403), publisher_unchanged]) as primary:
                items, reads, state = run_ingestion([source], {"publisher": {"etag": "publisher-etag"}}, tmp)
                self.assertEqual((items[0]["source_id"], items[0]["url"]), ("publisher", "https://example.com/story"))
                self.assertEqual((reads[0]["via"], reads[0]["primary_error"]), ("feedly", "HTTP 403"))
                _, unchanged, _ = run_ingestion([source], state, tmp)
                self.assertEqual(unchanged[0]["http_status"], 304)
                self.assertEqual(primary.call_args.args[-1], {"If-None-Match": "publisher-etag"})
            cache = {"sources": {url: {"etag": "publisher-etag", "consecutive_failures": 6}}}
            with patch("scripts.enhanced_scraper.polite_delay"), patch("scripts.enhanced_scraper.requests.Session") as session:
                session.return_value.get.side_effect = [requests.Timeout(), publisher_unchanged]
                policy = {"retry_attempts": 1}
                entries = fetch_rss(url, policy, cache, feedly_fallback=True, feedly_timezone="America/Toronto")
                self.assertEqual(entries[0]["link"], "https://example.com/story")
                self.assertTrue(entries[0]["pubDate"].endswith("-05:00"))
                self.assertEqual(cache["sources"][url]["via"], "feedly")
                self.assertEqual(cache["sources"][url]["etag"], "publisher-etag")
                self.assertEqual(fetch_rss(url, policy, cache, feedly_fallback=True), [])
                self.assertNotIn("via", cache["sources"][url])
            self.assertEqual(index.call_count, 2)
            self.assertEqual(index.call_args.kwargs["params"]["streamId"], stream)
            self.assertNotIn("If-None-Match", index.call_args.kwargs["headers"])

    def test_syndication_requires_articles_from_the_exact_feed(self):
        url = "https://example.com/rss"
        another = "feed/https://example.com/other-section"
        with self.assertRaisesRegex(ValueError, "different publisher stream"):
            parse_feedly_items({"id": another}, url)
        with self.assertRaisesRegex(ValueError, "no dated articles"):
            parse_feedly_items({"id": "feed/" + url, "items": [{"origin": {"streamId": another}}]}, url)

    def test_broad_ai_reads_atom_entries_with_alternate_links(self):
        atom = b"""<feed xmlns="http://www.w3.org/2005/Atom"><entry>
          <title>Business Insider story</title><id>urn:example:article</id>
          <link rel="self" href="https://example.com/api/item"/>
          <link rel="alternate" href="https://example.com/story"/>
          <updated>2020-11-20T15:00:00Z</updated><content>A summary</content>
        </entry></feed>"""
        with patch("scripts.enhanced_scraper.polite_delay"), patch("scripts.enhanced_scraper.requests.Session") as session:
            response = session.return_value.get.return_value
            response.status_code, response.content, response.headers = 200, atom, {}
            entries = fetch_rss("https://example.com/feed", {"retry_attempts": 1}, {})
        self.assertEqual(entries, [{"title": "Business Insider story", "link": "https://example.com/story",
                                    "description": "A summary", "pubDate": "2020-11-20T15:00:00Z"}])

    def test_rss_dates_handle_us_time_zones_and_future_placeholders(self):
        body = RSS_BODY.replace("</channel>", """<item><title>Unpublished</title>
          <pubDate>Fri, 01 Jan 9999 00:00:00 +0000</pubDate></item></channel>""")
        self.assertEqual([item["title"] for item in parse_feed_items(body)], ["Example Item"])
        self.assertEqual(parse_feed_date("Tue, 17 Nov 2026 09:00:00 EST").isoformat(), "2026-11-17T09:00:00-05:00")

    def test_ingestion_retries_after_cookie_preflight_on_403(self):
        session = CookiePreflightSession()
        source = {
            "id": "rss_cookie_feed",
            "type": "rss",
            "name": "Cookie Feed",
            "url": "https://example.com/feed",
            "category": "rss",
            "authority_weight": 0.5,
        }

        with tempfile.TemporaryDirectory() as temp_dir:
            with patch("pipeline.ingest.requests.Session", return_value=session):
                raw_items, fetch_rows, _state = run_ingestion([source], {}, temp_dir, config={"request_timeout_sec": 5})

        self.assertTrue(session.head_called)
        self.assertEqual(session.get_calls, 2)
        self.assertEqual(fetch_rows[0]["http_status"], 200)
        self.assertEqual(fetch_rows[0]["item_count"], 1)
        self.assertEqual(raw_items[0]["title"], "Example Item")


if __name__ == "__main__":
    unittest.main()
