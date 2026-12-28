# Pipeline Report

- Timestamp: 2026-12-28T12:25:46.114411Z
- Sources configured: 95
- Raw items: 4450
- Stories: 4413
- Clusters: 4379
- LLM: {'status': 'ok', 'calls': 305, 'ok': 305, 'errors': 0, 'skipped': 0, 'by_kind': {'ai_relevance': 126, 'importance': 103, 'output_cleanup': 50}, 'stages': {'enrichment': {'status': 'ok', 'calls': 26, 'ok': 26, 'errors': 0, 'skipped': 0, 'backlog': {'embeddings': {'before': 50, 'remaining': 0}, 'summaries': {'before': 50, 'remaining': 26}}}, 'publish': {'status': 'ok', 'calls': 279, 'ok': 279, 'errors': 0, 'skipped': 0, 'by_kind': {'ai_relevance': 126, 'importance': 103, 'output_cleanup': 50}, 'by_model': {'openai/gpt-6-luna': 279}, 'backlog': {'ai_relevance': {'before': 126, 'remaining': 0}, 'importance': {'before': 0, 'remaining': 0}, 'output_cleanup': {'before': 50, 'remaining': 0}}, 'backlog_remaining': 0}}, 'backlog': {'embeddings': {'before': 50, 'remaining': 0}, 'summaries': {'before': 50, 'remaining': 26}, 'ai_relevance': {'before': 126, 'remaining': 0}, 'importance': {'before': 0, 'remaining': 0}, 'output_cleanup': {'before': 50, 'remaining': 0}}, 'backlog_remaining': 26}

## LLM Calls
- Total: 305
- Enrichment: 26
- Publish: 279

## Enrichment Backlog
- Remaining: 26
- embeddings: 0
- summaries: 26
- ai_relevance: 0
- importance: 0
- output_cleanup: 0

## Stage Timings (seconds)
- load_sources_and_state: 0.04
- ingestion: 27.16
- normalize: 0.19
- dedupe: 0.13
- llm_enrich: 41.88
- cluster: 0.28
- score: 0.04
- write_intermediate_outputs: 0.59
- publish: 663.16
- persist_llm_cache: 0.29