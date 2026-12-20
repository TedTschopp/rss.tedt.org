# Pipeline Report

- Timestamp: 2026-12-20T14:18:45.777086Z
- Sources configured: 95
- Raw items: 4176
- Stories: 4140
- Clusters: 4107
- LLM: {'status': 'ok', 'calls': 127, 'ok': 127, 'errors': 0, 'skipped': 0, 'by_kind': {'ai_relevance': 57, 'importance': 39, 'output_cleanup': 20}, 'stages': {'enrichment': {'status': 'ok', 'calls': 11, 'ok': 11, 'errors': 0, 'skipped': 0, 'backlog': {'embeddings': {'before': 20, 'remaining': 0}, 'summaries': {'before': 20, 'remaining': 10}}}, 'publish': {'status': 'ok', 'calls': 116, 'ok': 116, 'errors': 0, 'skipped': 0, 'by_kind': {'ai_relevance': 57, 'importance': 39, 'output_cleanup': 20}, 'by_model': {'openai/gpt-6-luna': 116}, 'backlog': {'ai_relevance': {'before': 57, 'remaining': 0}, 'importance': {'before': 0, 'remaining': 0}, 'output_cleanup': {'before': 20, 'remaining': 0}}, 'backlog_remaining': 0}}, 'backlog': {'embeddings': {'before': 20, 'remaining': 0}, 'summaries': {'before': 20, 'remaining': 10}, 'ai_relevance': {'before': 57, 'remaining': 0}, 'importance': {'before': 0, 'remaining': 0}, 'output_cleanup': {'before': 20, 'remaining': 0}}, 'backlog_remaining': 10}

## LLM Calls
- Total: 127
- Enrichment: 11
- Publish: 116

## Enrichment Backlog
- Remaining: 10
- embeddings: 0
- summaries: 10
- ai_relevance: 0
- importance: 0
- output_cleanup: 0

## Stage Timings (seconds)
- load_sources_and_state: 0.05
- ingestion: 27.46
- normalize: 0.18
- dedupe: 0.13
- llm_enrich: 20.86
- cluster: 0.30
- score: 0.04
- write_intermediate_outputs: 0.55
- publish: 271.46
- persist_llm_cache: 0.29