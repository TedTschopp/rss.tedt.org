# Pipeline Report

- Timestamp: 2026-12-21T04:38:20.317331Z
- Sources configured: 95
- Raw items: 4182
- Stories: 4141
- Clusters: 4109
- LLM: {'status': 'ok', 'calls': 167, 'ok': 167, 'errors': 0, 'skipped': 0, 'by_kind': {'ai_relevance': 75, 'importance': 61, 'output_cleanup': 20}, 'stages': {'enrichment': {'status': 'ok', 'calls': 11, 'ok': 11, 'errors': 0, 'skipped': 0, 'backlog': {'embeddings': {'before': 20, 'remaining': 0}, 'summaries': {'before': 20, 'remaining': 10}}}, 'publish': {'status': 'ok', 'calls': 156, 'ok': 156, 'errors': 0, 'skipped': 0, 'by_kind': {'ai_relevance': 75, 'importance': 61, 'output_cleanup': 20}, 'by_model': {'openai/gpt-6-luna': 156}, 'backlog': {'ai_relevance': {'before': 75, 'remaining': 0}, 'importance': {'before': 0, 'remaining': 0}, 'output_cleanup': {'before': 20, 'remaining': 0}}, 'backlog_remaining': 0}}, 'backlog': {'embeddings': {'before': 20, 'remaining': 0}, 'summaries': {'before': 20, 'remaining': 10}, 'ai_relevance': {'before': 75, 'remaining': 0}, 'importance': {'before': 0, 'remaining': 0}, 'output_cleanup': {'before': 20, 'remaining': 0}}, 'backlog_remaining': 10}

## LLM Calls
- Total: 167
- Enrichment: 11
- Publish: 156

## Enrichment Backlog
- Remaining: 10
- embeddings: 0
- summaries: 10
- ai_relevance: 0
- importance: 0
- output_cleanup: 0

## Stage Timings (seconds)
- load_sources_and_state: 0.05
- ingestion: 26.85
- normalize: 0.18
- dedupe: 0.13
- llm_enrich: 15.02
- cluster: 0.30
- score: 0.03
- write_intermediate_outputs: 0.54
- publish: 372.79
- persist_llm_cache: 0.28