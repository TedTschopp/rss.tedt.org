# Pipeline Report

- Timestamp: 2026-12-10T19:29:47.468203Z
- Sources configured: 95
- Raw items: 4830
- Stories: 4788
- Clusters: 4749
- LLM: {'status': 'ok', 'calls': 429, 'ok': 429, 'errors': 0, 'skipped': 0, 'by_kind': {'ai_relevance': 199, 'importance': 154, 'output_cleanup': 50}, 'stages': {'enrichment': {'status': 'ok', 'calls': 26, 'ok': 26, 'errors': 0, 'skipped': 0, 'backlog': {'embeddings': {'before': 50, 'remaining': 0}, 'summaries': {'before': 50, 'remaining': 25}}}, 'publish': {'status': 'ok', 'calls': 403, 'ok': 403, 'errors': 0, 'skipped': 0, 'by_kind': {'ai_relevance': 199, 'importance': 154, 'output_cleanup': 50}, 'by_model': {'openai/gpt-4.1-mini': 403}, 'backlog': {'ai_relevance': {'before': 199, 'remaining': 0}, 'importance': {'before': 0, 'remaining': 0}, 'output_cleanup': {'before': 50, 'remaining': 0}}, 'backlog_remaining': 0}}, 'backlog': {'embeddings': {'before': 50, 'remaining': 0}, 'summaries': {'before': 50, 'remaining': 25}, 'ai_relevance': {'before': 199, 'remaining': 0}, 'importance': {'before': 0, 'remaining': 0}, 'output_cleanup': {'before': 50, 'remaining': 0}}, 'backlog_remaining': 25}

## LLM Calls
- Total: 429
- Enrichment: 26
- Publish: 403

## Enrichment Backlog
- Remaining: 25
- embeddings: 0
- summaries: 25
- ai_relevance: 0
- importance: 0
- output_cleanup: 0

## Stage Timings (seconds)
- load_sources_and_state: 0.04
- ingestion: 27.13
- normalize: 0.22
- dedupe: 0.16
- llm_enrich: 47.18
- cluster: 0.33
- score: 0.04
- write_intermediate_outputs: 0.66
- publish: 2256.72
- persist_llm_cache: 0.30