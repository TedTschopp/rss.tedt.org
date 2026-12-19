# January 14, 2027 OpenAI API migration

Prepared 2026-12-19 on local branch `codex/openai-2027-retirement`, starting at
`b47b23dda4512676162dfff236384d2060d0b969`. This work is separate from the YesterdAI edition gap.
No production pipeline, publication, push, secret change, or live model call was performed.

## Confirmed API contract

The [deprecation list](https://developers.openai.com/api/docs/deprecations) retires
GPT-4o, GPT-4o mini, GPT-4.1 and GPT-4.1 mini on January 14, 2027 and recommends Luna.
The [deployment checklist](https://developers.openai.com/api/docs/guides/deployment-checklist)
recommends representative evaluation of quality, latency and cost, preserving effective
reasoning effort, and removing temperature when reasoning is enabled. It recommends Responses
for new work; this migration retains the supported text-only Chat Completions contract.

[Luna's model page](https://developers.openai.com/api/docs/models/gpt-6-luna) confirms
Chat Completions, streaming and structured outputs, a 1,050,000-token context, 128,000 maximum
output tokens, and effort `none`. We explicitly select `none` to retain the old workload's
non-reasoning role. No tools are used. Standard prices per million tokens: $0.10 input,
$0.01 cached input, $0.125 cache writes, $0.50 output. Processing tiers, regions, long context
and future prices can change costs.

The [Chat Completions reference](https://developers.openai.com/api/reference/resources/chat/subresources/completions/methods/create)
confirms `POST https://api.openai.com/v1/chat/completions`, `messages`,
`reasoning_effort`, strict `response_format.json_schema`, and `max_completion_tokens`,
which includes visible and reasoning tokens. Returned JSON text is read from
`choices[0].message.content`; refusals, non-object JSON and truncated completions fail
before caching. Existing `json_object` prompt overrides retain that format; strict settings
are added only to JSON-schema requests. Response usage and HTTP latency remain in the existing call log.

## Inventory and final behavior

| Location | Default / override / fallback |
| --- | --- |
| `pipeline/chat_models.py`, `constants.py` | Per-task `None` selects the provider default. Direct OpenAI: `openai/gpt-6-luna`; GitHub Models retains its own `openai/gpt-4.1-mini` default. |
| `pipeline/llm_client.py` | Summary, title, description, combined cleanup, AI relevance, importance all resolve the client's default when omitted. Direct OpenAI strips `openai/` on the wire. |
| `pipeline/llm_enrich.py` | Summary uses the provider-aware resolver. Embeddings remain `openai/text-embedding-3-small` at `/v1/embeddings`. |
| `pipeline/publish.py` | Relevance, importance and cleanup resolve the provider default. Title/description fallback methods inherit the same client default. |
| `scripts/enhanced_scraper.py` | Aggregated-feed relevance and importance fallbacks also follow the resolved provider, including its environment fallback. |
| `.github/workflows/scrape-and-generate-rss.yml` | Existing direct-provider setting retained; the explicit importance override changes to `openai/gpt-6-luna`. Other chat tasks inherit Luna. |
| `pipeline/run_all.py` | `PIPELINE_SUMMARY_MODEL`, `PIPELINE_AI_RELEVANCE_MODEL`, `PIPELINE_IMPORTANCE_MODEL`, `PIPELINE_OUTPUT_CLEANUP_MODEL` remain explicit overrides. Known checked-in overrides are migrated. External runtime overrides must be reviewed before rollout; no production settings were inspected. |
| Provider / endpoint / auth | `PIPELINE_LLM_PROVIDER`; `PIPELINE_OPENAI_BASE_URL` / config base URL; standalone client `OPENAI_BASE_URL`; `OPENAI_API_KEY` or existing Actions WIF. Authentication behavior is unchanged. No credentials were read from files or printed. |
| Config files | `sources.yml` supplies ranking and sources; `_config.yml` supplies legacy aggregation settings. Neither pins an affected model in this checkout. |

The GitHub endpoint is a separate service. Its Luna availability was not confirmed, so the
OpenAI retirement is not used to assume that service supports Luna. Its old model spelling
remaining in code and tests is intentional. Explicit user model overrides are honored,
including pre-retirement models; those overrides will fail after shutdown if left unchanged.

Direct API budgets are explicit and checked in `OpenAIAPIClient.CHAT_TOKEN_BUDGETS`:

| Task | Maximum completion tokens |
| --- | ---: |
| Summary | 1,200 |
| Title rewrite | 384 |
| Description rewrite | 1,200 |
| Combined cleanup | 1,600 |
| Relevance | 1,024 |
| Importance | 2,048 |

These are initial application limits, not measured optimums. Luna uses effort `none` and
omits temperature. Supported GPT-6 overrides use `none` for Luna/Terra and `low` otherwise;
nonzero reasoning shares the same budget and needs a live truncation check. Prompts and
rubrics are unchanged. Existing summaries and importance grades are reused; relevance and
cleanup hashes include model IDs, so changing models can create a fresh backlog. Do not
clear the cache or launch a backfill to validate this migration.

## Evidence: quality, latency and cost

[Historical baseline](../../reports/openai-retirement/baseline.json) reproduces the
[December 18 report](https://github.com/TedTschopp/rss.tedt.org/blob/b47b23dda4512676162dfff236384d2060d0b969/reports/pipeline_report.md):
74 relevance + 60 importance + 20 cleanup = 154 successful publish calls.

- **Quality:** Fixtures verify JSON contracts, all six client methods, provider defaults,
  explicit overrides and generated feed content through the real CLI. They do not establish
  semantic quality, rubric agreement, headline fidelity or hallucination rate for Luna.
- **Latency:** The saved GPT-4.1 mini log totals 230,168 ms relevance, 308,605 ms importance
  and 66,915 ms cleanup HTTP time. The publish stage was 732.01 seconds. These are historical
  observations. Mock test durations say nothing about Luna's API latency.
- **Cost:** Saved successful responses used 732,991 prompt tokens (385,280 cached) and
  35,223 completion tokens. At Luna's documented rates, the same tokens would cost about
  $0.05624 with identical hits and no cache-write premium, $0.09091 with uncached input,
  or $0.10924 if all input were billed as cache writes. These are projections, excluding
  unlogged retry usage, not measured Luna spending. Four retries were recorded for importance.

No `OPENAI_API_KEY` or approved personal test credential was present. The conditional live
probe was skipped. No live quality, latency, cost or project-model access has been verified.
The subsequent [local diff review](../../reports/openai-retirement/REVIEW.md) records fixes and regression coverage.

## Run the checks and the bounded probe

From this repository:

```sh
python -m scripts.article_cache_archive restore
python -m unittest discover -s tests
python -m unittest discover -s tests -p test_openai_migration.py -v
```

The restore command reconstructs the ignored runtime SQLite cache from the public Git
archive. It does not ingest feeds or publish. The migration test invokes the actual
`pipeline.run_all.main()` entry point with one RSS fixture, mocked HTTP and temporary
output directories. It checks all four enrichment/publish tasks plus generated RSS/API.
All unexpected HTTP is rejected in that test.

For a future approved personal test, save **one** public feed item as a JSON object with
`title`, `summary`, `url` and optional public `article` text. First inspect the offline mode:

```sh
python -m scripts.openai_migration_probe --item /tmp/public-item.json
```

Only after personal test credentials are approved and accessible in the current process:

```sh
python -m scripts.openai_migration_probe --item /tmp/public-item.json --live --personal-test-key
```

This script sends at most four calls for that same item, without retries, embeddings,
feed fetching, cache writes or publication. It ignores WIF and alternate base URLs.
It emits outputs, usage, successful-call HTTP latency and an explicitly estimated cost, never keys.
On the first request or parsing failure it stops, retains completed rows, appends an error row
with elapsed attempt time, prints the partial report and exits nonzero. Missing or failed-call
usage has an unknown cost (`null`), rather than a zero estimate; reconcile billed usage separately.
Do not paste a key into the command or commit its output if it contains non-public content.
Review factual accuracy and unchanged rubric decisions against saved output with the same
human rubric; record success, corrections and every failed/retried call's usage separately.
One item is a smoke test, not a representative quality evaluation.

## Rollout and rollback

1. Review the diff and fixture results; inspect external model overrides without exposing
   their secrets. Confirm the target personal OpenAI project's Luna access and shutdown metadata.
2. Run the single-item probe above using an approved personal test key. Record quality,
   HTTP latency and usage/cost separately. Verify schema strictness and that no budget truncates.
3. Compare representative saved tasks offline using a consistent human rubric before traffic
   moves. Set explicit success, correction, latency and cost-per-success targets; current mocks
   do not justify a production cutover.
4. After separate approval, roll out a small normal schedule with conservative call limits.
   Relevance/cleanup cache misses may increase calls. Track error rate, backlog, `length`,
   usage, retries, cache writes and total cost per successful task. No production validation
   or deployment is authorized by this change.
5. Before shutdown, code can be reverted and the four model overrides reset to the prior
   model. After shutdown, reverting to a retired model cannot restore service. Pause scheduled
   generation, retain last good feeds and caches, and use only a separately verified active
   model. Existing missing-credential mode skips enrichment and publishes degraded output;
   review that output locally before choosing it. Do not delete historical cache data.
