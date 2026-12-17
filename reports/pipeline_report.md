# Pipeline Report

- Timestamp: 2026-12-17T15:14:51.614776Z
- Sources configured: 95
- Raw items: 4524
- Stories: 4484
- Clusters: 4455
- LLM: {'status': 'degraded', 'calls': 162, 'ok': 161, 'errors': 1, 'skipped': 0, 'by_kind': {'ai_relevance': 72, 'importance': 59, 'output_cleanup': 20}, 'stages': {'enrichment': {'status': 'ok', 'calls': 11, 'ok': 11, 'errors': 0, 'skipped': 0, 'backlog': {'embeddings': {'before': 20, 'remaining': 0}, 'summaries': {'before': 20, 'remaining': 10}}}, 'publish': {'status': 'degraded', 'calls': 151, 'ok': 150, 'errors': 1, 'skipped': 0, 'by_kind': {'ai_relevance': 72, 'importance': 59, 'output_cleanup': 20}, 'by_model': {'openai/gpt-4.1-mini': 151}, 'backlog': {'ai_relevance': {'before': 72, 'remaining': 0}, 'importance': {'before': 0, 'remaining': 1}, 'output_cleanup': {'before': 20, 'remaining': 0}}, 'backlog_remaining': 1}}, 'backlog': {'embeddings': {'before': 20, 'remaining': 0}, 'summaries': {'before': 20, 'remaining': 10}, 'ai_relevance': {'before': 72, 'remaining': 0}, 'importance': {'before': 0, 'remaining': 1}, 'output_cleanup': {'before': 20, 'remaining': 0}}, 'backlog_remaining': 11}

## LLM Calls
- Total: 162
- Enrichment: 11
- Publish: 151

## Enrichment Backlog
- Remaining: 11
- embeddings: 0
- summaries: 10
- ai_relevance: 0
- importance: 1
- output_cleanup: 0

## Stage Timings (seconds)
- load_sources_and_state: 0.04
- ingestion: 28.95
- normalize: 0.20
- dedupe: 0.13
- llm_enrich: 19.15
- cluster: 0.29
- score: 0.04
- write_intermediate_outputs: 0.60
- publish: 828.94
- persist_llm_cache: 0.28