# Pipeline Report

- Timestamp: 2026-12-14T20:34:50.620682Z
- Sources configured: 95
- Raw items: 5017
- Stories: 4977
- Clusters: 4945
- LLM: {'status': 'ok', 'calls': 437, 'ok': 437, 'errors': 0, 'skipped': 0, 'by_kind': {'ai_relevance': 190, 'importance': 171, 'output_cleanup': 50}, 'stages': {'enrichment': {'status': 'ok', 'calls': 26, 'ok': 26, 'errors': 0, 'skipped': 0, 'backlog': {'embeddings': {'before': 50, 'remaining': 0}, 'summaries': {'before': 50, 'remaining': 25}}}, 'publish': {'status': 'ok', 'calls': 411, 'ok': 411, 'errors': 0, 'skipped': 0, 'by_kind': {'ai_relevance': 190, 'importance': 171, 'output_cleanup': 50}, 'by_model': {'openai/gpt-4.1-mini': 411}, 'backlog': {'ai_relevance': {'before': 190, 'remaining': 0}, 'importance': {'before': 0, 'remaining': 0}, 'output_cleanup': {'before': 50, 'remaining': 0}}, 'backlog_remaining': 0}}, 'backlog': {'embeddings': {'before': 50, 'remaining': 0}, 'summaries': {'before': 50, 'remaining': 25}, 'ai_relevance': {'before': 190, 'remaining': 0}, 'importance': {'before': 0, 'remaining': 0}, 'output_cleanup': {'before': 50, 'remaining': 0}}, 'backlog_remaining': 25}

## LLM Calls
- Total: 437
- Enrichment: 26
- Publish: 411

## Enrichment Backlog
- Remaining: 25
- embeddings: 0
- summaries: 25
- ai_relevance: 0
- importance: 0
- output_cleanup: 0

## Stage Timings (seconds)
- load_sources_and_state: 0.04
- ingestion: 27.04
- normalize: 0.22
- dedupe: 0.15
- llm_enrich: 44.79
- cluster: 0.30
- score: 0.04
- write_intermediate_outputs: 0.66
- publish: 2142.59
- persist_llm_cache: 0.29