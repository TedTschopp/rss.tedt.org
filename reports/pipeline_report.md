# Pipeline Report

- Timestamp: 2026-12-31T16:14:12.843474Z
- Sources configured: 95
- Raw items: 4517
- Stories: 4481
- Clusters: 4447
- LLM: {'status': 'ok', 'calls': 163, 'ok': 163, 'errors': 0, 'skipped': 0, 'by_kind': {'ai_relevance': 76, 'importance': 56, 'output_cleanup': 20}, 'stages': {'enrichment': {'status': 'ok', 'calls': 11, 'ok': 11, 'errors': 0, 'skipped': 0, 'backlog': {'embeddings': {'before': 19, 'remaining': 0}, 'summaries': {'before': 20, 'remaining': 10}}}, 'publish': {'status': 'ok', 'calls': 152, 'ok': 152, 'errors': 0, 'skipped': 0, 'by_kind': {'ai_relevance': 76, 'importance': 56, 'output_cleanup': 20}, 'by_model': {'openai/gpt-6-luna': 152}, 'backlog': {'ai_relevance': {'before': 76, 'remaining': 0}, 'importance': {'before': 0, 'remaining': 0}, 'output_cleanup': {'before': 20, 'remaining': 0}}, 'backlog_remaining': 0}}, 'backlog': {'embeddings': {'before': 19, 'remaining': 0}, 'summaries': {'before': 20, 'remaining': 10}, 'ai_relevance': {'before': 76, 'remaining': 0}, 'importance': {'before': 0, 'remaining': 0}, 'output_cleanup': {'before': 20, 'remaining': 0}}, 'backlog_remaining': 10}

## LLM Calls
- Total: 163
- Enrichment: 11
- Publish: 152

## Enrichment Backlog
- Remaining: 10
- embeddings: 0
- summaries: 10
- ai_relevance: 0
- importance: 0
- output_cleanup: 0

## Stage Timings (seconds)
- load_sources_and_state: 0.03
- ingestion: 27.05
- normalize: 0.12
- dedupe: 0.11
- llm_enrich: 17.65
- cluster: 0.24
- score: 0.04
- write_intermediate_outputs: 0.56
- publish: 335.73
- persist_llm_cache: 0.31