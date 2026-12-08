# Pipeline Report

- Timestamp: 2026-12-08T15:33:25.947929Z
- Sources configured: 95
- Raw items: 4467
- Stories: 4428
- Clusters: 4396
- LLM: {'status': 'degraded', 'calls': 423, 'ok': 422, 'errors': 1, 'skipped': 0, 'by_kind': {'ai_relevance': 187, 'importance': 160, 'output_cleanup': 50}, 'stages': {'enrichment': {'status': 'ok', 'calls': 26, 'ok': 26, 'errors': 0, 'skipped': 0, 'backlog': {'embeddings': {'before': 50, 'remaining': 0}, 'summaries': {'before': 50, 'remaining': 25}}}, 'publish': {'status': 'degraded', 'calls': 397, 'ok': 396, 'errors': 1, 'skipped': 0, 'by_kind': {'ai_relevance': 187, 'importance': 160, 'output_cleanup': 50}, 'by_model': {'openai/gpt-4.1-mini': 397}, 'backlog': {'ai_relevance': {'before': 187, 'remaining': 0}, 'importance': {'before': 0, 'remaining': 1}, 'output_cleanup': {'before': 50, 'remaining': 0}}, 'backlog_remaining': 1}}, 'backlog': {'embeddings': {'before': 50, 'remaining': 0}, 'summaries': {'before': 50, 'remaining': 25}, 'ai_relevance': {'before': 187, 'remaining': 0}, 'importance': {'before': 0, 'remaining': 1}, 'output_cleanup': {'before': 50, 'remaining': 0}}, 'backlog_remaining': 26}

## LLM Calls
- Total: 423
- Enrichment: 26
- Publish: 397

## Enrichment Backlog
- Remaining: 26
- embeddings: 0
- summaries: 25
- ai_relevance: 0
- importance: 1
- output_cleanup: 0

## Stage Timings (seconds)
- load_sources_and_state: 0.03
- ingestion: 27.36
- normalize: 0.14
- dedupe: 0.11
- llm_enrich: 40.38
- cluster: 0.23
- score: 0.04
- write_intermediate_outputs: 0.55
- publish: 2379.63
- persist_llm_cache: 0.30