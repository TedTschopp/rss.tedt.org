# Pipeline Report

- Timestamp: 2026-11-30T07:03:31.389054Z
- Sources configured: 95
- Raw items: 4291
- Stories: 4262
- Clusters: 4231
- LLM: {'status': 'degraded', 'calls': 163, 'ok': 159, 'errors': 4, 'skipped': 0, 'by_kind': {'ai_relevance': 77, 'importance': 55, 'output_cleanup': 20}, 'stages': {'enrichment': {'status': 'ok', 'calls': 11, 'ok': 11, 'errors': 0, 'skipped': 0, 'backlog': {'embeddings': {'before': 20, 'remaining': 0}, 'summaries': {'before': 19, 'remaining': 9}}}, 'publish': {'status': 'degraded', 'calls': 152, 'ok': 148, 'errors': 4, 'skipped': 0, 'by_kind': {'ai_relevance': 77, 'importance': 55, 'output_cleanup': 20}, 'by_model': {'openai/gpt-4.1-mini': 152}, 'backlog': {'ai_relevance': {'before': 77, 'remaining': 1}, 'importance': {'before': 0, 'remaining': 3}, 'output_cleanup': {'before': 20, 'remaining': 0}}, 'backlog_remaining': 4}}, 'backlog': {'embeddings': {'before': 20, 'remaining': 0}, 'summaries': {'before': 19, 'remaining': 9}, 'ai_relevance': {'before': 77, 'remaining': 1}, 'importance': {'before': 0, 'remaining': 3}, 'output_cleanup': {'before': 20, 'remaining': 0}}, 'backlog_remaining': 13}

## LLM Calls
- Total: 163
- Enrichment: 11
- Publish: 152

## Enrichment Backlog
- Remaining: 13
- embeddings: 0
- summaries: 9
- ai_relevance: 1
- importance: 3
- output_cleanup: 0

## Stage Timings (seconds)
- load_sources_and_state: 0.03
- ingestion: 28.00
- normalize: 0.13
- dedupe: 0.10
- llm_enrich: 18.31
- cluster: 0.23
- score: 0.03
- write_intermediate_outputs: 0.55
- publish: 751.65
- persist_llm_cache: 0.27