# Pipeline Report

- Timestamp: 2026-11-29T12:45:30.111885Z
- Sources configured: 95
- Raw items: 4056
- Stories: 4028
- Clusters: 3997
- LLM: {'status': 'ok', 'calls': 232, 'ok': 232, 'errors': 0, 'skipped': 0, 'by_kind': {'ai_relevance': 91, 'importance': 65, 'output_cleanup': 50}, 'stages': {'enrichment': {'status': 'ok', 'calls': 26, 'ok': 26, 'errors': 0, 'skipped': 0, 'backlog': {'embeddings': {'before': 50, 'remaining': 0}, 'summaries': {'before': 50, 'remaining': 25}}}, 'publish': {'status': 'ok', 'calls': 206, 'ok': 206, 'errors': 0, 'skipped': 0, 'by_kind': {'ai_relevance': 91, 'importance': 65, 'output_cleanup': 50}, 'by_model': {'openai/gpt-4.1-mini': 206}, 'backlog': {'ai_relevance': {'before': 91, 'remaining': 0}, 'importance': {'before': 0, 'remaining': 0}, 'output_cleanup': {'before': 50, 'remaining': 0}}, 'backlog_remaining': 0}}, 'backlog': {'embeddings': {'before': 50, 'remaining': 0}, 'summaries': {'before': 50, 'remaining': 25}, 'ai_relevance': {'before': 91, 'remaining': 0}, 'importance': {'before': 0, 'remaining': 0}, 'output_cleanup': {'before': 50, 'remaining': 0}}, 'backlog_remaining': 25}

## LLM Calls
- Total: 232
- Enrichment: 26
- Publish: 206

## Enrichment Backlog
- Remaining: 25
- embeddings: 0
- summaries: 25
- ai_relevance: 0
- importance: 0
- output_cleanup: 0

## Stage Timings (seconds)
- load_sources_and_state: 0.04
- ingestion: 27.00
- normalize: 0.18
- dedupe: 0.12
- llm_enrich: 45.31
- cluster: 0.28
- score: 0.04
- write_intermediate_outputs: 0.53
- publish: 939.38
- persist_llm_cache: 0.28