# Pipeline Report

- Timestamp: 2026-12-03T18:17:37.229803Z
- Sources configured: 95
- Raw items: 6231
- Stories: 5229
- Clusters: 5196
- LLM: {'status': 'degraded', 'calls': 187, 'ok': 185, 'errors': 2, 'skipped': 0, 'by_kind': {'ai_relevance': 80, 'importance': 76, 'output_cleanup': 20}, 'stages': {'enrichment': {'status': 'ok', 'calls': 11, 'ok': 11, 'errors': 0, 'skipped': 0, 'backlog': {'embeddings': {'before': 20, 'remaining': 0}, 'summaries': {'before': 20, 'remaining': 10}}}, 'publish': {'status': 'degraded', 'calls': 176, 'ok': 174, 'errors': 2, 'skipped': 0, 'by_kind': {'ai_relevance': 80, 'importance': 76, 'output_cleanup': 20}, 'by_model': {'openai/gpt-4.1-mini': 176}, 'backlog': {'ai_relevance': {'before': 80, 'remaining': 0}, 'importance': {'before': 0, 'remaining': 2}, 'output_cleanup': {'before': 20, 'remaining': 0}}, 'backlog_remaining': 2}}, 'backlog': {'embeddings': {'before': 20, 'remaining': 0}, 'summaries': {'before': 20, 'remaining': 10}, 'ai_relevance': {'before': 80, 'remaining': 0}, 'importance': {'before': 0, 'remaining': 2}, 'output_cleanup': {'before': 20, 'remaining': 0}}, 'backlog_remaining': 12}

## LLM Calls
- Total: 187
- Enrichment: 11
- Publish: 176

## Enrichment Backlog
- Remaining: 12
- embeddings: 0
- summaries: 10
- ai_relevance: 0
- importance: 2
- output_cleanup: 0

## Stage Timings (seconds)
- load_sources_and_state: 0.04
- ingestion: 29.23
- normalize: 0.32
- dedupe: 0.18
- llm_enrich: 20.65
- cluster: 0.28
- score: 0.05
- write_intermediate_outputs: 0.79
- publish: 868.06
- persist_llm_cache: 0.27