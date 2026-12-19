# Pipeline Report

- Timestamp: 2026-12-19T19:46:08.641628Z
- Sources configured: 95
- Raw items: 4428
- Stories: 4390
- Clusters: 4358
- LLM: {'status': 'ok', 'calls': 141, 'ok': 141, 'errors': 0, 'skipped': 0, 'by_kind': {'ai_relevance': 61, 'importance': 49, 'output_cleanup': 20}, 'stages': {'enrichment': {'status': 'ok', 'calls': 11, 'ok': 11, 'errors': 0, 'skipped': 0, 'backlog': {'embeddings': {'before': 20, 'remaining': 0}, 'summaries': {'before': 20, 'remaining': 10}}}, 'publish': {'status': 'ok', 'calls': 130, 'ok': 130, 'errors': 0, 'skipped': 0, 'by_kind': {'ai_relevance': 61, 'importance': 49, 'output_cleanup': 20}, 'by_model': {'openai/gpt-6-luna': 130}, 'backlog': {'ai_relevance': {'before': 61, 'remaining': 0}, 'importance': {'before': 0, 'remaining': 0}, 'output_cleanup': {'before': 20, 'remaining': 0}}, 'backlog_remaining': 0}}, 'backlog': {'embeddings': {'before': 20, 'remaining': 0}, 'summaries': {'before': 20, 'remaining': 10}, 'ai_relevance': {'before': 61, 'remaining': 0}, 'importance': {'before': 0, 'remaining': 0}, 'output_cleanup': {'before': 20, 'remaining': 0}}, 'backlog_remaining': 10}

## LLM Calls
- Total: 141
- Enrichment: 11
- Publish: 130

## Enrichment Backlog
- Remaining: 10
- embeddings: 0
- summaries: 10
- ai_relevance: 0
- importance: 0
- output_cleanup: 0

## Stage Timings (seconds)
- load_sources_and_state: 0.05
- ingestion: 26.93
- normalize: 0.19
- dedupe: 0.13
- llm_enrich: 14.65
- cluster: 0.28
- score: 0.04
- write_intermediate_outputs: 0.58
- publish: 305.11
- persist_llm_cache: 0.28