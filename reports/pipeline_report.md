# Pipeline Report

- Timestamp: 2026-11-29T06:13:19.964776Z
- Sources configured: 95
- Raw items: 3585
- Stories: 3537
- Clusters: 3509
- LLM: {'status': 'ok', 'calls': 88, 'ok': 88, 'errors': 0, 'skipped': 0, 'by_kind': {'ai_relevance': 39, 'importance': 18, 'output_cleanup': 20}, 'stages': {'enrichment': {'status': 'ok', 'calls': 11, 'ok': 11, 'errors': 0, 'skipped': 0, 'backlog': {'embeddings': {'before': 20, 'remaining': 0}, 'summaries': {'before': 20, 'remaining': 10}}}, 'publish': {'status': 'ok', 'calls': 77, 'ok': 77, 'errors': 0, 'skipped': 0, 'by_kind': {'ai_relevance': 39, 'importance': 18, 'output_cleanup': 20}, 'by_model': {'openai/gpt-4.1-mini': 77}, 'backlog': {'ai_relevance': {'before': 39, 'remaining': 0}, 'importance': {'before': 0, 'remaining': 0}, 'output_cleanup': {'before': 20, 'remaining': 0}}, 'backlog_remaining': 0}}, 'backlog': {'embeddings': {'before': 20, 'remaining': 0}, 'summaries': {'before': 20, 'remaining': 10}, 'ai_relevance': {'before': 39, 'remaining': 0}, 'importance': {'before': 0, 'remaining': 0}, 'output_cleanup': {'before': 20, 'remaining': 0}}, 'backlog_remaining': 10}

## LLM Calls
- Total: 88
- Enrichment: 11
- Publish: 77

## Enrichment Backlog
- Remaining: 10
- embeddings: 0
- summaries: 10
- ai_relevance: 0
- importance: 0
- output_cleanup: 0

## Stage Timings (seconds)
- load_sources_and_state: 0.03
- ingestion: 26.36
- normalize: 0.08
- dedupe: 0.07
- llm_enrich: 14.62
- cluster: 0.17
- score: 0.02
- write_intermediate_outputs: 0.32
- publish: 236.38
- persist_llm_cache: 0.17