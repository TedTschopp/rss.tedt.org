# Pipeline Report

- Timestamp: 2026-12-06T06:33:39.965269Z
- Sources configured: 95
- Raw items: 4233
- Stories: 4195
- Clusters: 4163
- LLM: {'status': 'degraded', 'calls': 164, 'ok': 162, 'errors': 2, 'skipped': 0, 'by_kind': {'ai_relevance': 74, 'importance': 59, 'output_cleanup': 20}, 'stages': {'enrichment': {'status': 'ok', 'calls': 11, 'ok': 11, 'errors': 0, 'skipped': 0, 'backlog': {'embeddings': {'before': 20, 'remaining': 0}, 'summaries': {'before': 20, 'remaining': 10}}}, 'publish': {'status': 'degraded', 'calls': 153, 'ok': 151, 'errors': 2, 'skipped': 0, 'by_kind': {'ai_relevance': 74, 'importance': 59, 'output_cleanup': 20}, 'by_model': {'openai/gpt-4.1-mini': 153}, 'backlog': {'ai_relevance': {'before': 74, 'remaining': 0}, 'importance': {'before': 0, 'remaining': 2}, 'output_cleanup': {'before': 20, 'remaining': 0}}, 'backlog_remaining': 2}}, 'backlog': {'embeddings': {'before': 20, 'remaining': 0}, 'summaries': {'before': 20, 'remaining': 10}, 'ai_relevance': {'before': 74, 'remaining': 0}, 'importance': {'before': 0, 'remaining': 2}, 'output_cleanup': {'before': 20, 'remaining': 0}}, 'backlog_remaining': 12}

## LLM Calls
- Total: 164
- Enrichment: 11
- Publish: 153

## Enrichment Backlog
- Remaining: 12
- embeddings: 0
- summaries: 10
- ai_relevance: 0
- importance: 2
- output_cleanup: 0

## Stage Timings (seconds)
- load_sources_and_state: 0.03
- ingestion: 27.26
- normalize: 0.13
- dedupe: 0.10
- llm_enrich: 17.78
- cluster: 0.23
- score: 0.03
- write_intermediate_outputs: 0.57
- publish: 637.50
- persist_llm_cache: 0.27