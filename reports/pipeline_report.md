# Pipeline Report

- Timestamp: 2026-12-08T10:26:31.417326Z
- Sources configured: 95
- Raw items: 8438
- Stories: 6199
- Clusters: 6170
- LLM: {'status': 'degraded', 'calls': 191, 'ok': 189, 'errors': 2, 'skipped': 0, 'by_kind': {'ai_relevance': 80, 'importance': 80, 'output_cleanup': 20}, 'stages': {'enrichment': {'status': 'ok', 'calls': 11, 'ok': 11, 'errors': 0, 'skipped': 0, 'backlog': {'embeddings': {'before': 20, 'remaining': 0}, 'summaries': {'before': 20, 'remaining': 10}}}, 'publish': {'status': 'degraded', 'calls': 180, 'ok': 178, 'errors': 2, 'skipped': 0, 'by_kind': {'ai_relevance': 80, 'importance': 80, 'output_cleanup': 20}, 'by_model': {'openai/gpt-4.1-mini': 180}, 'backlog': {'ai_relevance': {'before': 80, 'remaining': 0}, 'importance': {'before': 0, 'remaining': 2}, 'output_cleanup': {'before': 20, 'remaining': 0}}, 'backlog_remaining': 2}}, 'backlog': {'embeddings': {'before': 20, 'remaining': 0}, 'summaries': {'before': 20, 'remaining': 10}, 'ai_relevance': {'before': 80, 'remaining': 0}, 'importance': {'before': 0, 'remaining': 2}, 'output_cleanup': {'before': 20, 'remaining': 0}}, 'backlog_remaining': 12}

## LLM Calls
- Total: 191
- Enrichment: 11
- Publish: 180

## Enrichment Backlog
- Remaining: 12
- embeddings: 0
- summaries: 10
- ai_relevance: 0
- importance: 2
- output_cleanup: 0

## Stage Timings (seconds)
- load_sources_and_state: 0.04
- ingestion: 27.26
- normalize: 0.49
- dedupe: 0.24
- llm_enrich: 16.28
- cluster: 0.31
- score: 0.04
- write_intermediate_outputs: 1.00
- publish: 735.86
- persist_llm_cache: 0.27