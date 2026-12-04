# Pipeline Report

- Timestamp: 2026-12-04T13:31:53.643194Z
- Sources configured: 95
- Raw items: 6459
- Stories: 5025
- Clusters: 4995
- LLM: {'status': 'degraded', 'calls': 181, 'ok': 178, 'errors': 3, 'skipped': 0, 'by_kind': {'ai_relevance': 76, 'importance': 74, 'output_cleanup': 20}, 'stages': {'enrichment': {'status': 'ok', 'calls': 11, 'ok': 11, 'errors': 0, 'skipped': 0, 'backlog': {'embeddings': {'before': 20, 'remaining': 0}, 'summaries': {'before': 20, 'remaining': 10}}}, 'publish': {'status': 'degraded', 'calls': 170, 'ok': 167, 'errors': 3, 'skipped': 0, 'by_kind': {'ai_relevance': 76, 'importance': 74, 'output_cleanup': 20}, 'by_model': {'openai/gpt-4.1-mini': 170}, 'backlog': {'ai_relevance': {'before': 76, 'remaining': 0}, 'importance': {'before': 0, 'remaining': 3}, 'output_cleanup': {'before': 20, 'remaining': 0}}, 'backlog_remaining': 3}}, 'backlog': {'embeddings': {'before': 20, 'remaining': 0}, 'summaries': {'before': 20, 'remaining': 10}, 'ai_relevance': {'before': 76, 'remaining': 0}, 'importance': {'before': 0, 'remaining': 3}, 'output_cleanup': {'before': 20, 'remaining': 0}}, 'backlog_remaining': 13}

## LLM Calls
- Total: 181
- Enrichment: 11
- Publish: 170

## Enrichment Backlog
- Remaining: 13
- embeddings: 0
- summaries: 10
- ai_relevance: 0
- importance: 3
- output_cleanup: 0

## Stage Timings (seconds)
- load_sources_and_state: 0.02
- ingestion: 27.46
- normalize: 0.20
- dedupe: 0.12
- llm_enrich: 21.85
- cluster: 0.18
- score: 0.03
- write_intermediate_outputs: 0.52
- publish: 899.45
- persist_llm_cache: 0.21