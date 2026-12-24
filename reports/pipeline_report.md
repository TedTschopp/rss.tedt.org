# Pipeline Report

- Timestamp: 2026-12-24T05:24:05.542934Z
- Sources configured: 95
- Raw items: 4471
- Stories: 4412
- Clusters: 4379
- LLM: {'status': 'ok', 'calls': 147, 'ok': 147, 'errors': 0, 'skipped': 0, 'by_kind': {'ai_relevance': 69, 'importance': 47, 'output_cleanup': 20}, 'stages': {'enrichment': {'status': 'ok', 'calls': 11, 'ok': 11, 'errors': 0, 'skipped': 0, 'backlog': {'embeddings': {'before': 19, 'remaining': 0}, 'summaries': {'before': 20, 'remaining': 10}}}, 'publish': {'status': 'ok', 'calls': 136, 'ok': 136, 'errors': 0, 'skipped': 0, 'by_kind': {'ai_relevance': 69, 'importance': 47, 'output_cleanup': 20}, 'by_model': {'openai/gpt-6-luna': 136}, 'backlog': {'ai_relevance': {'before': 69, 'remaining': 0}, 'importance': {'before': 0, 'remaining': 0}, 'output_cleanup': {'before': 20, 'remaining': 0}}, 'backlog_remaining': 0}}, 'backlog': {'embeddings': {'before': 19, 'remaining': 0}, 'summaries': {'before': 20, 'remaining': 10}, 'ai_relevance': {'before': 69, 'remaining': 0}, 'importance': {'before': 0, 'remaining': 0}, 'output_cleanup': {'before': 20, 'remaining': 0}}, 'backlog_remaining': 10}

## LLM Calls
- Total: 147
- Enrichment: 11
- Publish: 136

## Enrichment Backlog
- Remaining: 10
- embeddings: 0
- summaries: 10
- ai_relevance: 0
- importance: 0
- output_cleanup: 0

## Stage Timings (seconds)
- load_sources_and_state: 0.03
- ingestion: 27.13
- normalize: 0.12
- dedupe: 0.09
- llm_enrich: 17.88
- cluster: 0.20
- score: 0.03
- write_intermediate_outputs: 0.41
- publish: 327.99
- persist_llm_cache: 0.19