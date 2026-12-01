# Pipeline Report

- Timestamp: 2026-12-01T22:36:41.769471Z
- Sources configured: 95
- Raw items: 4752
- Stories: 4706
- Clusters: 4674
- LLM: {'status': 'degraded', 'calls': 432, 'ok': 429, 'errors': 3, 'skipped': 0, 'by_kind': {'ai_relevance': 195, 'importance': 162, 'output_cleanup': 49}, 'stages': {'enrichment': {'status': 'ok', 'calls': 26, 'ok': 26, 'errors': 0, 'skipped': 0, 'backlog': {'embeddings': {'before': 50, 'remaining': 0}, 'summaries': {'before': 49, 'remaining': 24}}}, 'publish': {'status': 'degraded', 'calls': 406, 'ok': 403, 'errors': 3, 'skipped': 0, 'by_kind': {'ai_relevance': 195, 'importance': 162, 'output_cleanup': 49}, 'by_model': {'openai/gpt-4.1-mini': 406}, 'backlog': {'ai_relevance': {'before': 195, 'remaining': 0}, 'importance': {'before': 0, 'remaining': 3}, 'output_cleanup': {'before': 49, 'remaining': 0}}, 'backlog_remaining': 3}}, 'backlog': {'embeddings': {'before': 50, 'remaining': 0}, 'summaries': {'before': 49, 'remaining': 24}, 'ai_relevance': {'before': 195, 'remaining': 0}, 'importance': {'before': 0, 'remaining': 3}, 'output_cleanup': {'before': 49, 'remaining': 0}}, 'backlog_remaining': 27}

## LLM Calls
- Total: 432
- Enrichment: 26
- Publish: 406

## Enrichment Backlog
- Remaining: 27
- embeddings: 0
- summaries: 24
- ai_relevance: 0
- importance: 3
- output_cleanup: 0

## Stage Timings (seconds)
- load_sources_and_state: 0.02
- ingestion: 27.65
- normalize: 0.11
- dedupe: 0.08
- llm_enrich: 43.42
- cluster: 0.18
- score: 0.03
- write_intermediate_outputs: 0.44
- publish: 2404.29
- persist_llm_cache: 0.23