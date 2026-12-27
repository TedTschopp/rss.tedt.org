# Pipeline Report

- Timestamp: 2026-12-27T20:36:46.303680Z
- Sources configured: 95
- Raw items: 3983
- Stories: 3947
- Clusters: 3916
- LLM: {'status': 'ok', 'calls': 111, 'ok': 111, 'errors': 0, 'skipped': 0, 'by_kind': {'ai_relevance': 46, 'importance': 34, 'output_cleanup': 20}, 'stages': {'enrichment': {'status': 'ok', 'calls': 11, 'ok': 11, 'errors': 0, 'skipped': 0, 'backlog': {'embeddings': {'before': 20, 'remaining': 0}, 'summaries': {'before': 20, 'remaining': 10}}}, 'publish': {'status': 'ok', 'calls': 100, 'ok': 100, 'errors': 0, 'skipped': 0, 'by_kind': {'ai_relevance': 46, 'importance': 34, 'output_cleanup': 20}, 'by_model': {'openai/gpt-6-luna': 100}, 'backlog': {'ai_relevance': {'before': 46, 'remaining': 0}, 'importance': {'before': 0, 'remaining': 0}, 'output_cleanup': {'before': 20, 'remaining': 0}}, 'backlog_remaining': 0}}, 'backlog': {'embeddings': {'before': 20, 'remaining': 0}, 'summaries': {'before': 20, 'remaining': 10}, 'ai_relevance': {'before': 46, 'remaining': 0}, 'importance': {'before': 0, 'remaining': 0}, 'output_cleanup': {'before': 20, 'remaining': 0}}, 'backlog_remaining': 10}

## LLM Calls
- Total: 111
- Enrichment: 11
- Publish: 100

## Enrichment Backlog
- Remaining: 10
- embeddings: 0
- summaries: 10
- ai_relevance: 0
- importance: 0
- output_cleanup: 0

## Stage Timings (seconds)
- load_sources_and_state: 0.05
- ingestion: 27.24
- normalize: 0.18
- dedupe: 0.12
- llm_enrich: 20.50
- cluster: 0.30
- score: 0.03
- write_intermediate_outputs: 0.53
- publish: 236.93
- persist_llm_cache: 0.28