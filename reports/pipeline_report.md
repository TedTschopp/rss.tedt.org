# Pipeline Report

- Timestamp: 2026-12-02T14:03:15.507485Z
- Sources configured: 95
- Raw items: 7145
- Stories: 5750
- Clusters: 5720
- LLM: {'status': 'degraded', 'calls': 185, 'ok': 184, 'errors': 1, 'skipped': 0, 'by_kind': {'ai_relevance': 77, 'importance': 77, 'output_cleanup': 20}, 'stages': {'enrichment': {'status': 'ok', 'calls': 11, 'ok': 11, 'errors': 0, 'skipped': 0, 'backlog': {'embeddings': {'before': 20, 'remaining': 0}, 'summaries': {'before': 20, 'remaining': 10}}}, 'publish': {'status': 'degraded', 'calls': 174, 'ok': 173, 'errors': 1, 'skipped': 0, 'by_kind': {'ai_relevance': 77, 'importance': 77, 'output_cleanup': 20}, 'by_model': {'openai/gpt-4.1-mini': 174}, 'backlog': {'ai_relevance': {'before': 77, 'remaining': 0}, 'importance': {'before': 0, 'remaining': 1}, 'output_cleanup': {'before': 20, 'remaining': 0}}, 'backlog_remaining': 1}}, 'backlog': {'embeddings': {'before': 20, 'remaining': 0}, 'summaries': {'before': 20, 'remaining': 10}, 'ai_relevance': {'before': 77, 'remaining': 0}, 'importance': {'before': 0, 'remaining': 1}, 'output_cleanup': {'before': 20, 'remaining': 0}}, 'backlog_remaining': 11}

## LLM Calls
- Total: 185
- Enrichment: 11
- Publish: 174

## Enrichment Backlog
- Remaining: 11
- embeddings: 0
- summaries: 10
- ai_relevance: 0
- importance: 1
- output_cleanup: 0

## Stage Timings (seconds)
- load_sources_and_state: 0.03
- ingestion: 26.97
- normalize: 0.25
- dedupe: 0.14
- llm_enrich: 20.43
- cluster: 0.23
- score: 0.04
- write_intermediate_outputs: 0.61
- publish: 1075.75
- persist_llm_cache: 0.18