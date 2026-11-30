# Pipeline Report

- Timestamp: 2026-11-30T21:15:35.679660Z
- Sources configured: 95
- Raw items: 4522
- Stories: 4482
- Clusters: 4450
- LLM: {'status': 'degraded', 'calls': 176, 'ok': 175, 'errors': 1, 'skipped': 0, 'by_kind': {'ai_relevance': 78, 'importance': 67, 'output_cleanup': 20}, 'stages': {'enrichment': {'status': 'ok', 'calls': 11, 'ok': 11, 'errors': 0, 'skipped': 0, 'backlog': {'embeddings': {'before': 20, 'remaining': 0}, 'summaries': {'before': 20, 'remaining': 10}}}, 'publish': {'status': 'degraded', 'calls': 165, 'ok': 164, 'errors': 1, 'skipped': 0, 'by_kind': {'ai_relevance': 78, 'importance': 67, 'output_cleanup': 20}, 'by_model': {'openai/gpt-4.1-mini': 165}, 'backlog': {'ai_relevance': {'before': 78, 'remaining': 0}, 'importance': {'before': 0, 'remaining': 1}, 'output_cleanup': {'before': 20, 'remaining': 0}}, 'backlog_remaining': 1}}, 'backlog': {'embeddings': {'before': 20, 'remaining': 0}, 'summaries': {'before': 20, 'remaining': 10}, 'ai_relevance': {'before': 78, 'remaining': 0}, 'importance': {'before': 0, 'remaining': 1}, 'output_cleanup': {'before': 20, 'remaining': 0}}, 'backlog_remaining': 11}

## LLM Calls
- Total: 176
- Enrichment: 11
- Publish: 165

## Enrichment Backlog
- Remaining: 11
- embeddings: 0
- summaries: 10
- ai_relevance: 0
- importance: 1
- output_cleanup: 0

## Stage Timings (seconds)
- load_sources_and_state: 0.02
- ingestion: 28.64
- normalize: 0.10
- dedupe: 0.08
- llm_enrich: 16.59
- cluster: 0.18
- score: 0.03
- write_intermediate_outputs: 0.37
- publish: 854.66
- persist_llm_cache: 0.21