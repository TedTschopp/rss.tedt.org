# Pipeline Report

- Timestamp: 2026-12-19T09:49:48.604989Z
- Sources configured: 95
- Raw items: 3939
- Stories: 3899
- Clusters: 3868
- LLM: {'status': 'ok', 'calls': 361, 'ok': 361, 'errors': 0, 'skipped': 0, 'by_kind': {'ai_relevance': 200, 'importance': 85, 'output_cleanup': 50}, 'stages': {'enrichment': {'status': 'ok', 'calls': 26, 'ok': 26, 'errors': 0, 'skipped': 0, 'backlog': {'embeddings': {'before': 49, 'remaining': 0}, 'summaries': {'before': 49, 'remaining': 24}}}, 'publish': {'status': 'ok', 'calls': 335, 'ok': 335, 'errors': 0, 'skipped': 0, 'by_kind': {'ai_relevance': 200, 'importance': 85, 'output_cleanup': 50}, 'by_model': {'openai/gpt-6-luna': 335}, 'backlog': {'ai_relevance': {'before': 200, 'remaining': 0}, 'importance': {'before': 0, 'remaining': 0}, 'output_cleanup': {'before': 50, 'remaining': 0}}, 'backlog_remaining': 0}}, 'backlog': {'embeddings': {'before': 49, 'remaining': 0}, 'summaries': {'before': 49, 'remaining': 24}, 'ai_relevance': {'before': 200, 'remaining': 0}, 'importance': {'before': 0, 'remaining': 0}, 'output_cleanup': {'before': 50, 'remaining': 0}}, 'backlog_remaining': 24}

## LLM Calls
- Total: 361
- Enrichment: 26
- Publish: 335

## Enrichment Backlog
- Remaining: 24
- embeddings: 0
- summaries: 24
- ai_relevance: 0
- importance: 0
- output_cleanup: 0

## Stage Timings (seconds)
- load_sources_and_state: 0.04
- ingestion: 26.64
- normalize: 0.16
- dedupe: 0.12
- llm_enrich: 44.88
- cluster: 0.29
- score: 0.03
- write_intermediate_outputs: 0.52
- publish: 674.83
- persist_llm_cache: 0.28