# Pipeline Report

- Timestamp: 2026-12-05T06:46:52.220808Z
- Sources configured: 95
- Raw items: 4199
- Stories: 4166
- Clusters: 4134
- LLM: {'status': 'degraded', 'calls': 124, 'ok': 120, 'errors': 4, 'skipped': 0, 'by_kind': {'ai_relevance': 54, 'importance': 39, 'output_cleanup': 20}, 'stages': {'enrichment': {'status': 'ok', 'calls': 11, 'ok': 11, 'errors': 0, 'skipped': 0, 'backlog': {'embeddings': {'before': 20, 'remaining': 0}, 'summaries': {'before': 20, 'remaining': 10}}}, 'publish': {'status': 'degraded', 'calls': 113, 'ok': 109, 'errors': 4, 'skipped': 0, 'by_kind': {'ai_relevance': 54, 'importance': 39, 'output_cleanup': 20}, 'by_model': {'openai/gpt-4.1-mini': 113}, 'backlog': {'ai_relevance': {'before': 54, 'remaining': 0}, 'importance': {'before': 1, 'remaining': 4}, 'output_cleanup': {'before': 20, 'remaining': 0}}, 'backlog_remaining': 4}}, 'backlog': {'embeddings': {'before': 20, 'remaining': 0}, 'summaries': {'before': 20, 'remaining': 10}, 'ai_relevance': {'before': 54, 'remaining': 0}, 'importance': {'before': 1, 'remaining': 4}, 'output_cleanup': {'before': 20, 'remaining': 0}}, 'backlog_remaining': 14}

## LLM Calls
- Total: 124
- Enrichment: 11
- Publish: 113

## Enrichment Backlog
- Remaining: 14
- embeddings: 0
- summaries: 10
- ai_relevance: 0
- importance: 4
- output_cleanup: 0

## Stage Timings (seconds)
- load_sources_and_state: 0.03
- ingestion: 27.93
- normalize: 0.13
- dedupe: 0.09
- llm_enrich: 22.03
- cluster: 0.23
- score: 0.03
- write_intermediate_outputs: 0.54
- publish: 567.35
- persist_llm_cache: 0.27