# Validation log — 2026-12-19

Base: `b47b23dda4512676162dfff236384d2060d0b969`.
Runtime: Python 3.12.14 in `/workspace/rss-venv`; dependencies installed from `requirements.txt`.

| Check | Result |
| --- | --- |
| Local article archive restore | Passed: 37,244 public archived records reconstructed in ignored SQLite runtime database. No feeds ingested or published. |
| `python -m unittest discover -s tests` | 174 tests passed, including the review regressions. |
| Dedicated `test_openai_migration.py` | Eleven passed; all six chat methods, defaults/overrides/provider separation, invalid/refused/truncated JSON, JSON-mode overrides, padded provider aliases, partial probe reports, missing/null usage, and the real pipeline CLI. |
| Actual `pipeline.run_all.main()` | Passed with one RSS fixture, mocked HTTP and temporary directories; produced a valid API feed and RSS. Enrichment, relevance, importance and cleanup used Luna-compatible wire requests. Unexpected HTTP was rejected. |
| Single-item probe offline entry point | Passed; reports zero network requests. Live mode was not invoked. |
| `git diff --check` | Passed. |
| Live smoke test | Skipped: no approved personal test key accessible in the environment. |

Initial broad tests found the clean checkout lacked its ignored runtime article database.
Restoring it with the repository's own `scripts.article_cache_archive restore` command fixed
that setup issue. One existing assertion was updated to use the provider-default resolver
because an unset per-task override is now represented by `None`. The final suite passes.

The migration CLI integration test runs in a temporary working directory. It does not run
production ingestion, use Actions credentials, write production feeds, update production
caches or trigger publication. All test credentials are synthetic placeholders. The probe
requires explicit live and personal-test flags and bypasses WIF and alternate base URLs.

[Baseline](baseline.json) uses saved public call-log observations, not live Luna results.
Mock test duration is not model latency; no live quality or cost was measured. Semantic
rubric agreement, project access, actual schema handling, token budgets and billed usage
remain live-verification tasks described in the operations migration guide.

Full command logs are in the sibling `openai-retirement-project/validation/` handoff folder.

[Review findings and fixes](REVIEW.md) include reproduced failures before the corresponding fixes. The final logs replace the initial migration run logs in the project handoff folder.
