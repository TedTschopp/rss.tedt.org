# Pipeline Report

- Timestamp: 2026-12-28T05:19:17.041178Z
- Sources configured: 95
- Raw items: 4222
- Stories: 4187
- Clusters: 4154
- LLM: {'status': 'ok', 'calls': 139, 'ok': 139, 'errors': 0, 'skipped': 0, 'by_kind': {'ai_relevance': 61, 'importance': 47, 'output_cleanup': 20}, 'stages': {'enrichment': {'status': 'ok', 'calls': 11, 'ok': 11, 'errors': 0, 'skipped': 0, 'backlog': {'embeddings': {'before': 20, 'remaining': 0}, 'summaries': {'before': 20, 'remaining': 11}}}, 'publish': {'status': 'ok', 'calls': 128, 'ok': 128, 'errors': 0, 'skipped': 0, 'by_kind': {'ai_relevance': 61, 'importance': 47, 'output_cleanup': 20}, 'by_model': {'openai/gpt-6-luna': 128}, 'backlog': {'ai_relevance': {'before': 61, 'remaining': 0}, 'importance': {'before': 0, 'remaining': 0}, 'output_cleanup': {'before': 20, 'remaining': 0}}, 'backlog_remaining': 0}}, 'backlog': {'embeddings': {'before': 20, 'remaining': 0}, 'summaries': {'before': 20, 'remaining': 11}, 'ai_relevance': {'before': 61, 'remaining': 0}, 'importance': {'before': 0, 'remaining': 0}, 'output_cleanup': {'before': 20, 'remaining': 0}}, 'backlog_remaining': 11}

## LLM Calls
- Total: 139
- Enrichment: 11
- Publish: 128

## Enrichment Backlog
- Remaining: 11
- embeddings: 0
- summaries: 11
- ai_relevance: 0
- importance: 0
- output_cleanup: 0

## Stage Timings (seconds)
- load_sources_and_state: 0.03
- ingestion: 27.88
- normalize: 0.10
- dedupe: 0.07
- llm_enrich: 13.33
- cluster: 0.17
- score: 0.03
- write_intermediate_outputs: 0.44
- publish: 316.84
- persist_llm_cache: 0.17