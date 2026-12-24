# Pipeline Report

- Timestamp: 2026-12-24T15:41:16.813327Z
- Sources configured: 95
- Raw items: 4547
- Stories: 4510
- Clusters: 4477
- LLM: {'status': 'ok', 'calls': 156, 'ok': 156, 'errors': 0, 'skipped': 0, 'by_kind': {'ai_relevance': 69, 'importance': 56, 'output_cleanup': 20}, 'stages': {'enrichment': {'status': 'ok', 'calls': 11, 'ok': 11, 'errors': 0, 'skipped': 0, 'backlog': {'embeddings': {'before': 20, 'remaining': 0}, 'summaries': {'before': 20, 'remaining': 10}}}, 'publish': {'status': 'ok', 'calls': 145, 'ok': 145, 'errors': 0, 'skipped': 0, 'by_kind': {'ai_relevance': 69, 'importance': 56, 'output_cleanup': 20}, 'by_model': {'openai/gpt-6-luna': 145}, 'backlog': {'ai_relevance': {'before': 69, 'remaining': 0}, 'importance': {'before': 0, 'remaining': 0}, 'output_cleanup': {'before': 20, 'remaining': 0}}, 'backlog_remaining': 0}}, 'backlog': {'embeddings': {'before': 20, 'remaining': 0}, 'summaries': {'before': 20, 'remaining': 10}, 'ai_relevance': {'before': 69, 'remaining': 0}, 'importance': {'before': 0, 'remaining': 0}, 'output_cleanup': {'before': 20, 'remaining': 0}}, 'backlog_remaining': 10}

## LLM Calls
- Total: 156
- Enrichment: 11
- Publish: 145

## Enrichment Backlog
- Remaining: 10
- embeddings: 0
- summaries: 10
- ai_relevance: 0
- importance: 0
- output_cleanup: 0

## Stage Timings (seconds)
- load_sources_and_state: 0.03
- ingestion: 27.06
- normalize: 0.13
- dedupe: 0.11
- llm_enrich: 17.19
- cluster: 0.24
- score: 0.04
- write_intermediate_outputs: 0.54
- publish: 368.65
- persist_llm_cache: 0.31