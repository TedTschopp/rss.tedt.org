# Pipeline Report

- Timestamp: 2026-12-27T15:18:49.891120Z
- Sources configured: 95
- Raw items: 4212
- Stories: 4177
- Clusters: 4145
- LLM: {'status': 'ok', 'calls': 131, 'ok': 131, 'errors': 0, 'skipped': 0, 'by_kind': {'ai_relevance': 61, 'importance': 39, 'output_cleanup': 20}, 'stages': {'enrichment': {'status': 'ok', 'calls': 11, 'ok': 11, 'errors': 0, 'skipped': 0, 'backlog': {'embeddings': {'before': 20, 'remaining': 0}, 'summaries': {'before': 20, 'remaining': 10}}}, 'publish': {'status': 'ok', 'calls': 120, 'ok': 120, 'errors': 0, 'skipped': 0, 'by_kind': {'ai_relevance': 61, 'importance': 39, 'output_cleanup': 20}, 'by_model': {'openai/gpt-6-luna': 120}, 'backlog': {'ai_relevance': {'before': 61, 'remaining': 0}, 'importance': {'before': 0, 'remaining': 0}, 'output_cleanup': {'before': 20, 'remaining': 0}}, 'backlog_remaining': 0}}, 'backlog': {'embeddings': {'before': 20, 'remaining': 0}, 'summaries': {'before': 20, 'remaining': 10}, 'ai_relevance': {'before': 61, 'remaining': 0}, 'importance': {'before': 0, 'remaining': 0}, 'output_cleanup': {'before': 20, 'remaining': 0}}, 'backlog_remaining': 10}

## LLM Calls
- Total: 131
- Enrichment: 11
- Publish: 120

## Enrichment Backlog
- Remaining: 10
- embeddings: 0
- summaries: 10
- ai_relevance: 0
- importance: 0
- output_cleanup: 0

## Stage Timings (seconds)
- load_sources_and_state: 0.04
- ingestion: 27.80
- normalize: 0.19
- dedupe: 0.13
- llm_enrich: 19.41
- cluster: 0.30
- score: 0.04
- write_intermediate_outputs: 0.56
- publish: 272.11
- persist_llm_cache: 0.29