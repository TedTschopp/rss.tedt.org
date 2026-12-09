# Pipeline Report

- Timestamp: 2026-12-09T02:04:45.022220Z
- Sources configured: 95
- Raw items: 4488
- Stories: 4449
- Clusters: 4416
- LLM: {'status': 'degraded', 'calls': 176, 'ok': 172, 'errors': 4, 'skipped': 0, 'by_kind': {'ai_relevance': 80, 'importance': 65, 'output_cleanup': 20}, 'stages': {'enrichment': {'status': 'ok', 'calls': 11, 'ok': 11, 'errors': 0, 'skipped': 0, 'backlog': {'embeddings': {'before': 20, 'remaining': 0}, 'summaries': {'before': 20, 'remaining': 10}}}, 'publish': {'status': 'degraded', 'calls': 165, 'ok': 161, 'errors': 4, 'skipped': 0, 'by_kind': {'ai_relevance': 80, 'importance': 65, 'output_cleanup': 20}, 'by_model': {'openai/gpt-4.1-mini': 165}, 'backlog': {'ai_relevance': {'before': 80, 'remaining': 0}, 'importance': {'before': 0, 'remaining': 4}, 'output_cleanup': {'before': 20, 'remaining': 0}}, 'backlog_remaining': 4}}, 'backlog': {'embeddings': {'before': 20, 'remaining': 0}, 'summaries': {'before': 20, 'remaining': 10}, 'ai_relevance': {'before': 80, 'remaining': 0}, 'importance': {'before': 0, 'remaining': 4}, 'output_cleanup': {'before': 20, 'remaining': 0}}, 'backlog_remaining': 14}

## LLM Calls
- Total: 176
- Enrichment: 11
- Publish: 165

## Enrichment Backlog
- Remaining: 14
- embeddings: 0
- summaries: 10
- ai_relevance: 0
- importance: 4
- output_cleanup: 0

## Stage Timings (seconds)
- load_sources_and_state: 0.02
- ingestion: 27.47
- normalize: 0.10
- dedupe: 0.07
- llm_enrich: 23.25
- cluster: 0.16
- score: 0.03
- write_intermediate_outputs: 0.35
- publish: 935.31
- persist_llm_cache: 0.21