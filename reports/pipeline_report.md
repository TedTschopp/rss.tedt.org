# Pipeline Report

- Timestamp: 2026-12-06T17:08:24.961277Z
- Sources configured: 95
- Raw items: 4332
- Stories: 4300
- Clusters: 4268
- LLM: {'status': 'degraded', 'calls': 132, 'ok': 130, 'errors': 2, 'skipped': 0, 'by_kind': {'ai_relevance': 60, 'importance': 41, 'output_cleanup': 20}, 'stages': {'enrichment': {'status': 'ok', 'calls': 11, 'ok': 11, 'errors': 0, 'skipped': 0, 'backlog': {'embeddings': {'before': 20, 'remaining': 0}, 'summaries': {'before': 20, 'remaining': 10}}}, 'publish': {'status': 'degraded', 'calls': 121, 'ok': 119, 'errors': 2, 'skipped': 0, 'by_kind': {'ai_relevance': 60, 'importance': 41, 'output_cleanup': 20}, 'by_model': {'openai/gpt-4.1-mini': 121}, 'backlog': {'ai_relevance': {'before': 60, 'remaining': 0}, 'importance': {'before': 0, 'remaining': 2}, 'output_cleanup': {'before': 20, 'remaining': 0}}, 'backlog_remaining': 2}}, 'backlog': {'embeddings': {'before': 20, 'remaining': 0}, 'summaries': {'before': 20, 'remaining': 10}, 'ai_relevance': {'before': 60, 'remaining': 0}, 'importance': {'before': 0, 'remaining': 2}, 'output_cleanup': {'before': 20, 'remaining': 0}}, 'backlog_remaining': 12}

## LLM Calls
- Total: 132
- Enrichment: 11
- Publish: 121

## Enrichment Backlog
- Remaining: 12
- embeddings: 0
- summaries: 10
- ai_relevance: 0
- importance: 2
- output_cleanup: 0

## Stage Timings (seconds)
- load_sources_and_state: 0.04
- ingestion: 27.25
- normalize: 0.19
- dedupe: 0.13
- llm_enrich: 17.85
- cluster: 0.28
- score: 0.04
- write_intermediate_outputs: 0.57
- publish: 551.00
- persist_llm_cache: 0.28