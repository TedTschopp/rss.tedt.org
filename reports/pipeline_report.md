# Pipeline Report

- Timestamp: 2026-12-11T20:42:12.296066Z
- Sources configured: 95
- Raw items: 4734
- Stories: 4697
- Clusters: 4662
- LLM: {'status': 'degraded', 'calls': 403, 'ok': 401, 'errors': 2, 'skipped': 0, 'by_kind': {'ai_relevance': 194, 'importance': 133, 'output_cleanup': 50}, 'stages': {'enrichment': {'status': 'ok', 'calls': 26, 'ok': 26, 'errors': 0, 'skipped': 0, 'backlog': {'embeddings': {'before': 50, 'remaining': 0}, 'summaries': {'before': 50, 'remaining': 25}}}, 'publish': {'status': 'degraded', 'calls': 377, 'ok': 375, 'errors': 2, 'skipped': 0, 'by_kind': {'ai_relevance': 194, 'importance': 133, 'output_cleanup': 50}, 'by_model': {'openai/gpt-4.1-mini': 377}, 'backlog': {'ai_relevance': {'before': 194, 'remaining': 0}, 'importance': {'before': 0, 'remaining': 2}, 'output_cleanup': {'before': 50, 'remaining': 0}}, 'backlog_remaining': 2}}, 'backlog': {'embeddings': {'before': 50, 'remaining': 0}, 'summaries': {'before': 50, 'remaining': 25}, 'ai_relevance': {'before': 194, 'remaining': 0}, 'importance': {'before': 0, 'remaining': 2}, 'output_cleanup': {'before': 50, 'remaining': 0}}, 'backlog_remaining': 27}

## LLM Calls
- Total: 403
- Enrichment: 26
- Publish: 377

## Enrichment Backlog
- Remaining: 27
- embeddings: 0
- summaries: 25
- ai_relevance: 0
- importance: 2
- output_cleanup: 0

## Stage Timings (seconds)
- load_sources_and_state: 0.03
- ingestion: 27.24
- normalize: 0.14
- dedupe: 0.11
- llm_enrich: 45.29
- cluster: 0.23
- score: 0.04
- write_intermediate_outputs: 0.64
- publish: 2163.14
- persist_llm_cache: 0.32