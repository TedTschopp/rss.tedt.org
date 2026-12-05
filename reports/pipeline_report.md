# Pipeline Report

- Timestamp: 2026-12-05T12:59:26.141004Z
- Sources configured: 95
- Raw items: 4149
- Stories: 4116
- Clusters: 4084
- LLM: {'status': 'degraded', 'calls': 319, 'ok': 318, 'errors': 1, 'skipped': 0, 'by_kind': {'ai_relevance': 140, 'importance': 103, 'output_cleanup': 50}, 'stages': {'enrichment': {'status': 'ok', 'calls': 26, 'ok': 26, 'errors': 0, 'skipped': 0, 'backlog': {'embeddings': {'before': 50, 'remaining': 0}, 'summaries': {'before': 50, 'remaining': 25}}}, 'publish': {'status': 'degraded', 'calls': 293, 'ok': 292, 'errors': 1, 'skipped': 0, 'by_kind': {'ai_relevance': 140, 'importance': 103, 'output_cleanup': 50}, 'by_model': {'openai/gpt-4.1-mini': 293}, 'backlog': {'ai_relevance': {'before': 140, 'remaining': 1}, 'importance': {'before': 1, 'remaining': 0}, 'output_cleanup': {'before': 50, 'remaining': 0}}, 'backlog_remaining': 1}}, 'backlog': {'embeddings': {'before': 50, 'remaining': 0}, 'summaries': {'before': 50, 'remaining': 25}, 'ai_relevance': {'before': 140, 'remaining': 1}, 'importance': {'before': 1, 'remaining': 0}, 'output_cleanup': {'before': 50, 'remaining': 0}}, 'backlog_remaining': 26}

## LLM Calls
- Total: 319
- Enrichment: 26
- Publish: 293

## Enrichment Backlog
- Remaining: 26
- embeddings: 0
- summaries: 25
- ai_relevance: 1
- importance: 0
- output_cleanup: 0

## Stage Timings (seconds)
- load_sources_and_state: 0.04
- ingestion: 27.93
- normalize: 0.15
- dedupe: 0.12
- llm_enrich: 50.88
- cluster: 0.27
- score: 0.03
- write_intermediate_outputs: 0.49
- publish: 1515.73
- persist_llm_cache: 0.25