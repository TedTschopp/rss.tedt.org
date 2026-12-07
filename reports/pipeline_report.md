# Pipeline Report

- Timestamp: 2026-12-07T21:49:41.570814Z
- Sources configured: 95
- Raw items: 4384
- Stories: 4344
- Clusters: 4310
- LLM: {'status': 'degraded', 'calls': 170, 'ok': 166, 'errors': 4, 'skipped': 0, 'by_kind': {'ai_relevance': 77, 'importance': 62, 'output_cleanup': 20}, 'stages': {'enrichment': {'status': 'ok', 'calls': 11, 'ok': 11, 'errors': 0, 'skipped': 0, 'backlog': {'embeddings': {'before': 20, 'remaining': 0}, 'summaries': {'before': 20, 'remaining': 11}}}, 'publish': {'status': 'degraded', 'calls': 159, 'ok': 155, 'errors': 4, 'skipped': 0, 'by_kind': {'ai_relevance': 77, 'importance': 62, 'output_cleanup': 20}, 'by_model': {'openai/gpt-4.1-mini': 159}, 'backlog': {'ai_relevance': {'before': 77, 'remaining': 0}, 'importance': {'before': 0, 'remaining': 4}, 'output_cleanup': {'before': 20, 'remaining': 0}}, 'backlog_remaining': 4}}, 'backlog': {'embeddings': {'before': 20, 'remaining': 0}, 'summaries': {'before': 20, 'remaining': 11}, 'ai_relevance': {'before': 77, 'remaining': 0}, 'importance': {'before': 0, 'remaining': 4}, 'output_cleanup': {'before': 20, 'remaining': 0}}, 'backlog_remaining': 15}

## LLM Calls
- Total: 170
- Enrichment: 11
- Publish: 159

## Enrichment Backlog
- Remaining: 15
- embeddings: 0
- summaries: 11
- ai_relevance: 0
- importance: 4
- output_cleanup: 0

## Stage Timings (seconds)
- load_sources_and_state: 0.03
- ingestion: 27.28
- normalize: 0.14
- dedupe: 0.10
- llm_enrich: 18.91
- cluster: 0.23
- score: 0.03
- write_intermediate_outputs: 0.52
- publish: 807.69
- persist_llm_cache: 0.27