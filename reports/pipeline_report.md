# Pipeline Report

- Timestamp: 2026-11-29T03:36:33.236286Z
- Sources configured: 95
- Raw items: 3400
- Stories: 3369
- Clusters: 3341
- LLM: {'status': 'degraded', 'calls': 41, 'ok': 40, 'errors': 1, 'skipped': 0, 'by_kind': {'ai_relevance': 14, 'importance': 8, 'output_cleanup': 13}, 'stages': {'enrichment': {'status': 'ok', 'calls': 6, 'ok': 6, 'errors': 0, 'skipped': 0, 'backlog': {'embeddings': {'before': 1, 'remaining': 0}, 'summaries': {'before': 5, 'remaining': 0}}}, 'publish': {'status': 'degraded', 'calls': 35, 'ok': 34, 'errors': 1, 'skipped': 0, 'by_kind': {'ai_relevance': 14, 'importance': 8, 'output_cleanup': 13}, 'by_model': {'openai/gpt-4.1-mini': 35}, 'backlog': {'ai_relevance': {'before': 14, 'remaining': 0}, 'importance': {'before': 0, 'remaining': 1}, 'output_cleanup': {'before': 13, 'remaining': 0}}, 'backlog_remaining': 1}}, 'backlog': {'embeddings': {'before': 1, 'remaining': 0}, 'summaries': {'before': 5, 'remaining': 0}, 'ai_relevance': {'before': 14, 'remaining': 0}, 'importance': {'before': 0, 'remaining': 1}, 'output_cleanup': {'before': 13, 'remaining': 0}}, 'backlog_remaining': 1}

## LLM Calls
- Total: 41
- Enrichment: 6
- Publish: 35

## Enrichment Backlog
- Remaining: 1
- embeddings: 0
- summaries: 0
- ai_relevance: 0
- importance: 1
- output_cleanup: 0

## Stage Timings (seconds)
- load_sources_and_state: 0.03
- ingestion: 26.84
- normalize: 0.08
- dedupe: 0.06
- llm_enrich: 11.48
- cluster: 0.17
- score: 0.02
- write_intermediate_outputs: 0.30
- publish: 260.49
- persist_llm_cache: 0.19