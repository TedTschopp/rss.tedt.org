# Pipeline Report

- Timestamp: 2026-12-13T12:19:40.115021Z
- Sources configured: 95
- Raw items: 3917
- Stories: 3864
- Clusters: 3832
- LLM: {'status': 'ok', 'calls': 136, 'ok': 136, 'errors': 0, 'skipped': 0, 'by_kind': {'ai_relevance': 62, 'importance': 43, 'output_cleanup': 20}, 'stages': {'enrichment': {'status': 'ok', 'calls': 11, 'ok': 11, 'errors': 0, 'skipped': 0, 'backlog': {'embeddings': {'before': 20, 'remaining': 0}, 'summaries': {'before': 20, 'remaining': 10}}}, 'publish': {'status': 'ok', 'calls': 125, 'ok': 125, 'errors': 0, 'skipped': 0, 'by_kind': {'ai_relevance': 62, 'importance': 43, 'output_cleanup': 20}, 'by_model': {'openai/gpt-4.1-mini': 125}, 'backlog': {'ai_relevance': {'before': 62, 'remaining': 0}, 'importance': {'before': 0, 'remaining': 0}, 'output_cleanup': {'before': 20, 'remaining': 0}}, 'backlog_remaining': 0}}, 'backlog': {'embeddings': {'before': 20, 'remaining': 0}, 'summaries': {'before': 20, 'remaining': 10}, 'ai_relevance': {'before': 62, 'remaining': 0}, 'importance': {'before': 0, 'remaining': 0}, 'output_cleanup': {'before': 20, 'remaining': 0}}, 'backlog_remaining': 10}

## LLM Calls
- Total: 136
- Enrichment: 11
- Publish: 125

## Enrichment Backlog
- Remaining: 10
- embeddings: 0
- summaries: 10
- ai_relevance: 0
- importance: 0
- output_cleanup: 0

## Stage Timings (seconds)
- load_sources_and_state: 0.03
- ingestion: 27.24
- normalize: 0.11
- dedupe: 0.08
- llm_enrich: 24.02
- cluster: 0.21
- score: 0.03
- write_intermediate_outputs: 0.36
- publish: 570.29
- persist_llm_cache: 0.18