# Pipeline Report

- Timestamp: 2026-12-23T15:47:38.448634Z
- Sources configured: 95
- Raw items: 4415
- Stories: 4379
- Clusters: 4347
- LLM: {'status': 'degraded', 'calls': 172, 'ok': 171, 'errors': 1, 'skipped': 0, 'by_kind': {'ai_relevance': 76, 'importance': 65, 'output_cleanup': 20}, 'stages': {'enrichment': {'status': 'ok', 'calls': 11, 'ok': 11, 'errors': 0, 'skipped': 0, 'backlog': {'embeddings': {'before': 20, 'remaining': 0}, 'summaries': {'before': 20, 'remaining': 10}}}, 'publish': {'status': 'degraded', 'calls': 161, 'ok': 160, 'errors': 1, 'skipped': 0, 'by_kind': {'ai_relevance': 76, 'importance': 65, 'output_cleanup': 20}, 'by_model': {'openai/gpt-6-luna': 161}, 'backlog': {'ai_relevance': {'before': 76, 'remaining': 0}, 'importance': {'before': 0, 'remaining': 0}, 'output_cleanup': {'before': 20, 'remaining': 1}}, 'backlog_remaining': 1}}, 'backlog': {'embeddings': {'before': 20, 'remaining': 0}, 'summaries': {'before': 20, 'remaining': 10}, 'ai_relevance': {'before': 76, 'remaining': 0}, 'importance': {'before': 0, 'remaining': 0}, 'output_cleanup': {'before': 20, 'remaining': 1}}, 'backlog_remaining': 11}

## LLM Calls
- Total: 172
- Enrichment: 11
- Publish: 161

## Enrichment Backlog
- Remaining: 11
- embeddings: 0
- summaries: 10
- ai_relevance: 0
- importance: 0
- output_cleanup: 1

## Stage Timings (seconds)
- load_sources_and_state: 0.02
- ingestion: 26.79
- normalize: 0.11
- dedupe: 0.09
- llm_enrich: 15.77
- cluster: 0.21
- score: 0.03
- write_intermediate_outputs: 0.50
- publish: 415.66
- persist_llm_cache: 0.26