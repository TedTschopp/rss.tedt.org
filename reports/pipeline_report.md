# Pipeline Report

- Timestamp: 2026-12-05T17:09:06.808467Z
- Sources configured: 95
- Raw items: 4077
- Stories: 4042
- Clusters: 4009
- LLM: {'status': 'degraded', 'calls': 131, 'ok': 129, 'errors': 2, 'skipped': 0, 'by_kind': {'ai_relevance': 61, 'importance': 39, 'output_cleanup': 20}, 'stages': {'enrichment': {'status': 'ok', 'calls': 11, 'ok': 11, 'errors': 0, 'skipped': 0, 'backlog': {'embeddings': {'before': 20, 'remaining': 0}, 'summaries': {'before': 20, 'remaining': 10}}}, 'publish': {'status': 'degraded', 'calls': 120, 'ok': 118, 'errors': 2, 'skipped': 0, 'by_kind': {'ai_relevance': 61, 'importance': 39, 'output_cleanup': 20}, 'by_model': {'openai/gpt-4.1-mini': 120}, 'backlog': {'ai_relevance': {'before': 61, 'remaining': 0}, 'importance': {'before': 0, 'remaining': 2}, 'output_cleanup': {'before': 20, 'remaining': 0}}, 'backlog_remaining': 2}}, 'backlog': {'embeddings': {'before': 20, 'remaining': 0}, 'summaries': {'before': 20, 'remaining': 10}, 'ai_relevance': {'before': 61, 'remaining': 0}, 'importance': {'before': 0, 'remaining': 2}, 'output_cleanup': {'before': 20, 'remaining': 0}}, 'backlog_remaining': 12}

## LLM Calls
- Total: 131
- Enrichment: 11
- Publish: 120

## Enrichment Backlog
- Remaining: 12
- embeddings: 0
- summaries: 10
- ai_relevance: 0
- importance: 2
- output_cleanup: 0

## Stage Timings (seconds)
- load_sources_and_state: 0.03
- ingestion: 27.77
- normalize: 0.12
- dedupe: 0.09
- llm_enrich: 18.68
- cluster: 0.23
- score: 0.03
- write_intermediate_outputs: 0.56
- publish: 601.45
- persist_llm_cache: 0.27