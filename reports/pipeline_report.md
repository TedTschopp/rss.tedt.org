# Pipeline Report

- Timestamp: 2026-12-24T11:13:20.759280Z
- Sources configured: 95
- Raw items: 6135
- Stories: 5006
- Clusters: 4972
- LLM: {'status': 'ok', 'calls': 460, 'ok': 460, 'errors': 0, 'skipped': 0, 'by_kind': {'ai_relevance': 194, 'importance': 190, 'output_cleanup': 50}, 'stages': {'enrichment': {'status': 'ok', 'calls': 26, 'ok': 26, 'errors': 0, 'skipped': 0, 'backlog': {'embeddings': {'before': 50, 'remaining': 0}, 'summaries': {'before': 50, 'remaining': 25}}}, 'publish': {'status': 'ok', 'calls': 434, 'ok': 434, 'errors': 0, 'skipped': 0, 'by_kind': {'ai_relevance': 194, 'importance': 190, 'output_cleanup': 50}, 'by_model': {'openai/gpt-6-luna': 434}, 'backlog': {'ai_relevance': {'before': 194, 'remaining': 0}, 'importance': {'before': 0, 'remaining': 0}, 'output_cleanup': {'before': 50, 'remaining': 0}}, 'backlog_remaining': 0}}, 'backlog': {'embeddings': {'before': 50, 'remaining': 0}, 'summaries': {'before': 50, 'remaining': 25}, 'ai_relevance': {'before': 194, 'remaining': 0}, 'importance': {'before': 0, 'remaining': 0}, 'output_cleanup': {'before': 50, 'remaining': 0}}, 'backlog_remaining': 25}

## LLM Calls
- Total: 460
- Enrichment: 26
- Publish: 434

## Enrichment Backlog
- Remaining: 25
- embeddings: 0
- summaries: 25
- ai_relevance: 0
- importance: 0
- output_cleanup: 0

## Stage Timings (seconds)
- load_sources_and_state: 0.05
- ingestion: 27.24
- normalize: 0.32
- dedupe: 0.18
- llm_enrich: 38.16
- cluster: 0.31
- score: 0.04
- write_intermediate_outputs: 0.76
- publish: 1107.82
- persist_llm_cache: 0.31