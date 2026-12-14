# Pipeline Report

- Timestamp: 2026-12-14T06:31:06.055877Z
- Sources configured: 95
- Raw items: 5762
- Stories: 4836
- Clusters: 4806
- LLM: {'status': 'degraded', 'calls': 188, 'ok': 185, 'errors': 3, 'skipped': 0, 'by_kind': {'ai_relevance': 79, 'importance': 78, 'output_cleanup': 20}, 'stages': {'enrichment': {'status': 'ok', 'calls': 11, 'ok': 11, 'errors': 0, 'skipped': 0, 'backlog': {'embeddings': {'before': 19, 'remaining': 0}, 'summaries': {'before': 20, 'remaining': 10}}}, 'publish': {'status': 'degraded', 'calls': 177, 'ok': 174, 'errors': 3, 'skipped': 0, 'by_kind': {'ai_relevance': 79, 'importance': 78, 'output_cleanup': 20}, 'by_model': {'openai/gpt-4.1-mini': 177}, 'backlog': {'ai_relevance': {'before': 79, 'remaining': 0}, 'importance': {'before': 0, 'remaining': 3}, 'output_cleanup': {'before': 20, 'remaining': 0}}, 'backlog_remaining': 3}}, 'backlog': {'embeddings': {'before': 19, 'remaining': 0}, 'summaries': {'before': 20, 'remaining': 10}, 'ai_relevance': {'before': 79, 'remaining': 0}, 'importance': {'before': 0, 'remaining': 3}, 'output_cleanup': {'before': 20, 'remaining': 0}}, 'backlog_remaining': 13}

## LLM Calls
- Total: 188
- Enrichment: 11
- Publish: 177

## Enrichment Backlog
- Remaining: 13
- embeddings: 0
- summaries: 10
- ai_relevance: 0
- importance: 3
- output_cleanup: 0

## Stage Timings (seconds)
- load_sources_and_state: 0.03
- ingestion: 27.76
- normalize: 0.21
- dedupe: 0.13
- llm_enrich: 20.30
- cluster: 0.24
- score: 0.04
- write_intermediate_outputs: 0.71
- publish: 858.20
- persist_llm_cache: 0.27