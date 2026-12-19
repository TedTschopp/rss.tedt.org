# Pipeline Report

- Timestamp: 2026-12-19T14:06:11.949703Z
- Sources configured: 95
- Raw items: 4328
- Stories: 4270
- Clusters: 4239
- LLM: {'status': 'ok', 'calls': 153, 'ok': 153, 'errors': 0, 'skipped': 0, 'by_kind': {'ai_relevance': 70, 'importance': 52, 'output_cleanup': 20}, 'stages': {'enrichment': {'status': 'ok', 'calls': 11, 'ok': 11, 'errors': 0, 'skipped': 0, 'backlog': {'embeddings': {'before': 20, 'remaining': 0}, 'summaries': {'before': 20, 'remaining': 11}}}, 'publish': {'status': 'ok', 'calls': 142, 'ok': 142, 'errors': 0, 'skipped': 0, 'by_kind': {'ai_relevance': 70, 'importance': 52, 'output_cleanup': 20}, 'by_model': {'openai/gpt-6-luna': 142}, 'backlog': {'ai_relevance': {'before': 70, 'remaining': 0}, 'importance': {'before': 0, 'remaining': 0}, 'output_cleanup': {'before': 20, 'remaining': 0}}, 'backlog_remaining': 0}}, 'backlog': {'embeddings': {'before': 20, 'remaining': 0}, 'summaries': {'before': 20, 'remaining': 11}, 'ai_relevance': {'before': 70, 'remaining': 0}, 'importance': {'before': 0, 'remaining': 0}, 'output_cleanup': {'before': 20, 'remaining': 0}}, 'backlog_remaining': 11}

## LLM Calls
- Total: 153
- Enrichment: 11
- Publish: 142

## Enrichment Backlog
- Remaining: 11
- embeddings: 0
- summaries: 11
- ai_relevance: 0
- importance: 0
- output_cleanup: 0

## Stage Timings (seconds)
- load_sources_and_state: 0.03
- ingestion: 26.81
- normalize: 0.11
- dedupe: 0.09
- llm_enrich: 16.98
- cluster: 0.22
- score: 0.03
- write_intermediate_outputs: 0.40
- publish: 366.41
- persist_llm_cache: 0.19