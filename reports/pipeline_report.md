# Pipeline Report

- Timestamp: 2026-12-15T04:51:55.075917Z
- Sources configured: 95
- Raw items: 4321
- Stories: 4264
- Clusters: 4233
- LLM: {'status': 'degraded', 'calls': 155, 'ok': 154, 'errors': 1, 'skipped': 0, 'by_kind': {'ai_relevance': 73, 'importance': 51, 'output_cleanup': 20}, 'stages': {'enrichment': {'status': 'ok', 'calls': 11, 'ok': 11, 'errors': 0, 'skipped': 0, 'backlog': {'embeddings': {'before': 19, 'remaining': 0}, 'summaries': {'before': 18, 'remaining': 8}}}, 'publish': {'status': 'degraded', 'calls': 144, 'ok': 143, 'errors': 1, 'skipped': 0, 'by_kind': {'ai_relevance': 73, 'importance': 51, 'output_cleanup': 20}, 'by_model': {'openai/gpt-4.1-mini': 144}, 'backlog': {'ai_relevance': {'before': 73, 'remaining': 0}, 'importance': {'before': 0, 'remaining': 1}, 'output_cleanup': {'before': 20, 'remaining': 0}}, 'backlog_remaining': 1}}, 'backlog': {'embeddings': {'before': 19, 'remaining': 0}, 'summaries': {'before': 18, 'remaining': 8}, 'ai_relevance': {'before': 73, 'remaining': 0}, 'importance': {'before': 0, 'remaining': 1}, 'output_cleanup': {'before': 20, 'remaining': 0}}, 'backlog_remaining': 9}

## LLM Calls
- Total: 155
- Enrichment: 11
- Publish: 144

## Enrichment Backlog
- Remaining: 9
- embeddings: 0
- summaries: 8
- ai_relevance: 0
- importance: 1
- output_cleanup: 0

## Stage Timings (seconds)
- load_sources_and_state: 0.03
- ingestion: 27.05
- normalize: 0.12
- dedupe: 0.08
- llm_enrich: 19.27
- cluster: 0.20
- score: 0.03
- write_intermediate_outputs: 0.39
- publish: 556.11
- persist_llm_cache: 0.19