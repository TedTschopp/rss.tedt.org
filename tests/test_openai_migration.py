"""Offline wire contracts and the real pipeline CLI, isolated from repository output."""
import contextlib
from datetime import datetime, timezone
import io
import json
import os
from pathlib import Path
import shutil
import tempfile
import unittest
from unittest.mock import Mock, patch

import requests

from pipeline.chat_models import GITHUB_CHAT_MODEL, OPENAI_CHAT_MODEL, chat_model
from pipeline.constants import DEFAULT_PIPELINE_CONFIG
from pipeline.llm_client import GitHubModelsClient, OpenAIAPIClient
from pipeline.llm_enrich import _resolve_llm_client
from pipeline.run_all import _apply_env_overrides, main
from scripts.openai_migration_probe import main as probe_main, probe_item

ROOT = Path(__file__).resolve().parents[1]
FIXTURES = json.loads((ROOT / "tests/fixtures/openai_migration.json").read_text())


def completion(content, finish_reason="stop", refusal=None):
    response = Mock()
    response.raise_for_status.return_value = None
    response.json.return_value = {
        "choices": [{"finish_reason": finish_reason, "message": {
            "content": json.dumps(content), "refusal": refusal,
        }}],
        "usage": {"prompt_tokens": 100, "completion_tokens": 40,
                  "prompt_tokens_details": {"cached_tokens": 0},
                  "completion_tokens_details": {"reasoning_tokens": 0}},
    }
    return response


class OpenAIMigrationTests(unittest.TestCase):
    def test_defaults_and_all_explicit_env_overrides(self):
        keys = ("summary_model", "ai_relevance_model", "importance_model", "output_cleanup_model")
        for provider in ("openai", "openai-wif", "github_models"):
            for key in keys:
                with self.subTest(provider=provider, key=key):
                    cfg = {**DEFAULT_PIPELINE_CONFIG, "llm_provider": provider}
                    expected = GITHUB_CHAT_MODEL if provider == "github_models" else OPENAI_CHAT_MODEL
                    self.assertEqual(chat_model(cfg, key), expected)
                    cfg = _apply_env_overrides(cfg, {"PIPELINE_" + key.upper(): "custom-model"})
                    self.assertEqual(chat_model(cfg, key), "custom-model")

    def test_provider_whitespace_cannot_route_retiring_defaults_to_openai(self):
        for provider in (" OpenAI ", " OPENAI-WIF ", " openai_api\t"):
            cfg = {**DEFAULT_PIPELINE_CONFIG, "llm_provider": provider}
            with self.subTest(provider=provider), patch.dict(os.environ, {"OPENAI_API_KEY": "synthetic"}, clear=True):
                client, error, _label = _resolve_llm_client(cfg)
                self.assertIsInstance(client, OpenAIAPIClient)
                self.assertIsNone(error)
                self.assertEqual(chat_model(cfg, "summary_model"), client.default_chat_model)

    def test_json_object_prompt_override_keeps_its_valid_response_format(self):
        client = OpenAIAPIClient(api_key="synthetic")
        with patch.object(client, "_load_json_prompt", return_value={"type": "json_object"}), \
             patch.object(client.session, "post", return_value=completion(FIXTURES["story_enrichment"])) as post:
            client.summarize("Title", "Context")
        self.assertEqual(post.call_args.kwargs["json"]["response_format"], {"type": "json_object"})
        self.assertGreater(post.call_args.kwargs["json"]["max_completion_tokens"], 0)

    def test_probe_retains_successful_usage_if_a_later_call_fails(self):
        client = OpenAIAPIClient(api_key="synthetic")
        with patch.object(client.session, "post", side_effect=[completion(FIXTURES["story_enrichment"]), requests.Timeout()]) as post:
            result = probe_item({"title": "An AI model release", "summary": "A smaller model", "url": "https://example.com/ai-model"}, client)
        self.assertEqual(post.call_count, 2)
        self.assertEqual(result["status"], "error")
        self.assertEqual(result["calls"][0]["usage"]["completion_tokens"], 40)
        self.assertEqual(result["calls"][0]["status"], "ok")
        failed = result["calls"][1]
        self.assertEqual(failed["kind"], "ai_relevance")
        self.assertEqual(failed["status"], "error")
        self.assertEqual(failed["error"], "Timeout")
        self.assertIsNone(failed["standard_cost_estimate_usd"])

    def test_every_chat_method_has_compatible_bounded_json_request(self):
        client = OpenAIAPIClient(api_key="synthetic-test-placeholder")
        calls = [
            ("summarize", ["Title", "Context"], "story_enrichment"),
            ("rewrite_output_title", ["Title", "Context", "Article"], "output_title_rewrite"),
            ("rewrite_output_description", ["Title", "Context", "Article"], "output_description_rewrite"),
            ("rewrite_output_cleanup", ["Title", "Context", "Article"], "output_cleanup_rewrite"),
            ("check_ai_relevance", ["Title", "Context", "Rubric"], "ai_relevance_gate"),
            ("grade_importance", ["Title", "Context", "Rubric"], "importance_grading"),
        ]
        for method, args, schema_name in calls:
            with self.subTest(method=method), patch.object(client.session, "post", return_value=completion(FIXTURES[schema_name])) as post:
                result = getattr(client, method)(*args)
                wire = post.call_args.kwargs["json"]
                self.assertEqual(post.call_args.args[0], "https://api.openai.com/v1/chat/completions")
                self.assertEqual(wire["model"], "gpt-6-luna")
                self.assertEqual(wire["reasoning_effort"], "none")
                self.assertEqual(wire["messages"][0]["role"], "developer")
                self.assertNotIn("temperature", wire)
                self.assertNotIn("max_tokens", wire)
                self.assertEqual(wire["max_completion_tokens"], client.CHAT_TOKEN_BUDGETS[schema_name])
                self.assertTrue(wire["response_format"]["json_schema"]["strict"])
                self.assertEqual(result["model"], OPENAI_CHAT_MODEL)
                self.assertEqual(result["usage"]["completion_tokens"], 40)
                for key, value in FIXTURES[schema_name].items():
                    self.assertEqual(result[key], value)

    def test_explicit_model_and_github_payload_are_preserved(self):
        for client, model in ((OpenAIAPIClient(api_key="synthetic"), "gpt-6.1-terra"),
                              (GitHubModelsClient(token="synthetic"), GITHUB_CHAT_MODEL)):
            with patch.object(client.session, "post", return_value=completion(FIXTURES["story_enrichment"])) as post:
                client.summarize("Title", "Context", model=model)
                wire = post.call_args.kwargs["json"]
                self.assertEqual(wire["model"], client._request_model_name(model))
                self.assertEqual("temperature" in wire, isinstance(client, GitHubModelsClient) and not isinstance(client, OpenAIAPIClient))

    def test_invalid_refused_or_truncated_output_is_rejected(self):
        client = OpenAIAPIClient(api_key="synthetic")
        for response in (completion({}, finish_reason="length"), completion({}, refusal="Refused"),
                         completion([]), completion("not an object")):
            with patch.object(client.session, "post", return_value=response), self.assertRaises(ValueError):
                client.summarize("Title", "Context")
        with patch.object(client.session, "post", side_effect=requests.HTTPError("401")), self.assertRaises(requests.HTTPError):
            client.summarize("Title", "Context")

    def test_single_item_probe_makes_four_calls_without_publication(self):
        client = OpenAIAPIClient(api_key="synthetic")
        responses = [completion(FIXTURES[name]) for name in ("story_enrichment", "ai_relevance_gate", "importance_grading", "output_cleanup_rewrite")]
        with patch.object(client.session, "post", side_effect=responses) as post:
            result = probe_item({"title": "An AI model release", "summary": "A smaller model", "url": "https://example.com/ai-model"}, client)
        self.assertEqual(post.call_count, 4)
        self.assertEqual(result["item_count"], 1)
        self.assertEqual([row["kind"] for row in result["calls"]], ["summary", "ai_relevance", "importance", "output_cleanup"])
        self.assertIn("Human review required", result["quality"])
        self.assertAlmostEqual(result["calls"][0]["standard_cost_estimate_usd"], 0.00003)

    def test_probe_cli_reports_partial_usage_and_returns_failure_status(self):
        output = io.StringIO()
        with tempfile.TemporaryDirectory() as tmp:
            item_path = Path(tmp) / "item.json"
            item_path.write_text(json.dumps({"title": "AI story", "summary": "A smaller model", "url": "https://example.com/ai-model"}))
            with patch.dict(os.environ, {"OPENAI_API_KEY": "synthetic"}, clear=True), \
                 patch("sys.argv", ["openai_migration_probe", "--item", str(item_path), "--live", "--personal-test-key"]), \
                 patch("requests.sessions.Session.request", side_effect=AssertionError("Unexpected network")), \
                 patch("requests.sessions.Session.post", side_effect=[completion(FIXTURES["story_enrichment"]), requests.Timeout()]), \
                 contextlib.redirect_stdout(output):
                self.assertEqual(probe_main(), 1)
        report = json.loads(output.getvalue())
        self.assertEqual(report["attempted_calls"], 2)
        self.assertEqual(report["calls"][0]["usage"]["completion_tokens"], 40)
        self.assertIsNone(report["calls"][1]["standard_cost_estimate_usd"])
        self.assertNotIn("synthetic", output.getvalue())

    def test_probe_does_not_estimate_zero_spend_when_usage_is_missing(self):
        client = OpenAIAPIClient(api_key="synthetic")
        for usage in ({}, None):
            with self.subTest(usage=usage):
                response = completion(FIXTURES["story_enrichment"])
                response.json.return_value["usage"] = usage
                with patch.object(client.session, "post", return_value=response):
                    result = probe_item({"title": "AI story", "url": "https://example.com/ai-model"}, client)
                self.assertTrue(all(row["standard_cost_estimate_usd"] is None for row in result["calls"]))

    def test_real_cli_writes_only_to_temporary_directory_with_mocked_network(self):
        posts = []

        def model_post(_session, url, **kwargs):
            self.assertTrue(url.startswith("https://api.openai.com/v1/"))
            wire = kwargs["json"]
            posts.append(wire)
            if url.endswith("/embeddings"):
                response = Mock()
                response.raise_for_status.return_value = None
                response.json.return_value = {"data": [{"embedding": [1.0, 0.0, 0.0]}], "usage": {"total_tokens": 10}}
                return response
            self.assertEqual(wire["model"], "gpt-6-luna")
            return completion(FIXTURES[wire["response_format"]["json_schema"]["name"]])

        feed = Mock(status_code=200, headers={"content-type": "application/rss+xml"})
        feed.raise_for_status.return_value = None
        feed.text = f'''<rss version="2.0"><channel><title>Fixture</title><item>
        <title>Example Lab releases an AI model</title><link>https://example.com/ai-model</link>
        <description>A smaller AI model for local deployment.</description>
        <pubDate>{datetime.now(timezone.utc).strftime('%a, %d %b %Y %H:%M:%S GMT')}</pubDate>
        </item></channel></rss>'''
        env = {"OPENAI_API_KEY": "synthetic-test-placeholder", "PIPELINE_LLM_PROVIDER": "openai",
               "PIPELINE_LLM_RATE_LIMIT_MIN_INTERVAL_SEC": "0", "PIPELINE_OPENAI_RATE_LIMIT_REQUESTS_PER_MINUTE": "60000"}
        with tempfile.TemporaryDirectory() as tmp:
            for folder in ("prompts", "Docs/reference", "Docs/design/Prompts-Needed"):
                shutil.copytree(ROOT / folder, Path(tmp) / folder)
            (Path(tmp) / "sources.yml").write_text('sources:\n  - id: fixture\n    name: Fixture\n    type: rss\n    category: ai\n    url: https://example.com/feed\n')
            previous = Path.cwd()
            try:
                os.chdir(tmp)
                with patch.dict(os.environ, env, clear=True), patch("sys.argv", ["pipeline.run_all"]), \
                     patch("pipeline.ingest._get_source_response", return_value=feed), \
                     patch("pipeline.publish.fetch_article_markdown", return_value="A smaller AI model for local deployment."), \
                     patch("requests.sessions.Session.request", side_effect=AssertionError("Unexpected network")), \
                     patch("requests.sessions.Session.post", new=model_post), contextlib.redirect_stdout(io.StringIO()):
                    main()
                report = json.loads(Path("reports/pipeline_report.json").read_text())
                self.assertEqual(report["sources_configured"], 1)
                self.assertEqual(report["api_items"], 1)
                self.assertEqual(report["llm_status"]["errors"], 0)
                self.assertTrue(Path("feeds/top.xml").exists())
                payload = json.loads(Path("api/feed.json").read_text())
                self.assertIn("Example Lab", json.dumps(payload))
                schemas = {p["response_format"]["json_schema"]["name"] for p in posts if "response_format" in p}
                self.assertEqual(schemas, {"story_enrichment", "ai_relevance_gate", "importance_grading", "output_cleanup_rewrite"})
            finally:
                os.chdir(previous)


if __name__ == "__main__":
    unittest.main()
