# Pipeline Report

- Timestamp: 2026-12-20T04:07:48.035752Z
- Sources configured: 95
- Raw items: 4070
- Stories: 4013
- Clusters: 3981
- LLM: {'status': 'ok', 'calls': 124, 'ok': 124, 'errors': 0, 'skipped': 0, 'by_kind': {'ai_relevance': 57, 'importance': 36, 'output_cleanup': 20}, 'stages': {'enrichment': {'status': 'ok', 'calls': 11, 'ok': 11, 'errors': 0, 'skipped': 0, 'backlog': {'embeddings': {'before': 20, 'remaining': 0}, 'summaries': {'before': 20, 'remaining': 10}}}, 'publish': {'status': 'ok', 'calls': 113, 'ok': 113, 'errors': 0, 'skipped': 0, 'by_kind': {'ai_relevance': 57, 'importance': 36, 'output_cleanup': 20}, 'by_model': {'openai/gpt-6-luna': 113}, 'backlog': {'ai_relevance': {'before': 57, 'remaining': 0}, 'importance': {'before': 0, 'remaining': 0}, 'output_cleanup': {'before': 20, 'remaining': 0}}, 'backlog_remaining': 0}}, 'backlog': {'embeddings': {'before': 20, 'remaining': 0}, 'summaries': {'before': 20, 'remaining': 10}, 'ai_relevance': {'before': 57, 'remaining': 0}, 'importance': {'before': 0, 'remaining': 0}, 'output_cleanup': {'before': 20, 'remaining': 0}}, 'backlog_remaining': 10}

## LLM Calls
- Total: 124
- Enrichment: 11
- Publish: 113

## Enrichment Backlog
- Remaining: 10
- embeddings: 0
- summaries: 10
- ai_relevance: 0
- importance: 0
- output_cleanup: 0

## Stage Timings (seconds)
- load_sources_and_state: 0.03
- ingestion: 27.44
- normalize: 0.10
- dedupe: 0.08
- llm_enrich: 19.94
- cluster: 0.20
- score: 0.03
- write_intermediate_outputs: 0.37
- publish: 260.84
- persist_llm_cache: 0.19