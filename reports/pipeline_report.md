# Pipeline Report

- Timestamp: 2026-12-04T05:17:42.683788Z
- Sources configured: 95
- Raw items: 5291
- Stories: 4837
- Clusters: 4808
- LLM: {'status': 'ok', 'calls': 409, 'ok': 409, 'errors': 0, 'skipped': 0, 'by_kind': {'ai_relevance': 188, 'importance': 146, 'output_cleanup': 49}, 'stages': {'enrichment': {'status': 'ok', 'calls': 26, 'ok': 26, 'errors': 0, 'skipped': 0, 'backlog': {'embeddings': {'before': 50, 'remaining': 0}, 'summaries': {'before': 50, 'remaining': 25}}}, 'publish': {'status': 'ok', 'calls': 383, 'ok': 383, 'errors': 0, 'skipped': 0, 'by_kind': {'ai_relevance': 188, 'importance': 146, 'output_cleanup': 49}, 'by_model': {'openai/gpt-4.1-mini': 383}, 'backlog': {'ai_relevance': {'before': 188, 'remaining': 0}, 'importance': {'before': 1, 'remaining': 0}, 'output_cleanup': {'before': 49, 'remaining': 0}}, 'backlog_remaining': 0}}, 'backlog': {'embeddings': {'before': 50, 'remaining': 0}, 'summaries': {'before': 50, 'remaining': 25}, 'ai_relevance': {'before': 188, 'remaining': 0}, 'importance': {'before': 1, 'remaining': 0}, 'output_cleanup': {'before': 49, 'remaining': 0}}, 'backlog_remaining': 25}

## LLM Calls
- Total: 409
- Enrichment: 26
- Publish: 383

## Enrichment Backlog
- Remaining: 25
- embeddings: 0
- summaries: 25
- ai_relevance: 0
- importance: 0
- output_cleanup: 0

## Stage Timings (seconds)
- load_sources_and_state: 0.04
- ingestion: 27.29
- normalize: 0.26
- dedupe: 0.16
- llm_enrich: 51.69
- cluster: 0.30
- score: 0.05
- write_intermediate_outputs: 0.69
- publish: 1690.94
- persist_llm_cache: 0.29