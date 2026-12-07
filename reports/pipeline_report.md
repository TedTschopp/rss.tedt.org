# Pipeline Report

- Timestamp: 2026-12-07T14:37:20.095061Z
- Sources configured: 95
- Raw items: 4784
- Stories: 4747
- Clusters: 4713
- LLM: {'status': 'degraded', 'calls': 426, 'ok': 425, 'errors': 1, 'skipped': 0, 'by_kind': {'ai_relevance': 183, 'importance': 167, 'output_cleanup': 50}, 'stages': {'enrichment': {'status': 'ok', 'calls': 26, 'ok': 26, 'errors': 0, 'skipped': 0, 'backlog': {'embeddings': {'before': 49, 'remaining': 0}, 'summaries': {'before': 50, 'remaining': 25}}}, 'publish': {'status': 'degraded', 'calls': 400, 'ok': 399, 'errors': 1, 'skipped': 0, 'by_kind': {'ai_relevance': 183, 'importance': 167, 'output_cleanup': 50}, 'by_model': {'openai/gpt-4.1-mini': 400}, 'backlog': {'ai_relevance': {'before': 183, 'remaining': 0}, 'importance': {'before': 0, 'remaining': 1}, 'output_cleanup': {'before': 50, 'remaining': 0}}, 'backlog_remaining': 1}}, 'backlog': {'embeddings': {'before': 49, 'remaining': 0}, 'summaries': {'before': 50, 'remaining': 25}, 'ai_relevance': {'before': 183, 'remaining': 0}, 'importance': {'before': 0, 'remaining': 1}, 'output_cleanup': {'before': 50, 'remaining': 0}}, 'backlog_remaining': 26}

## LLM Calls
- Total: 426
- Enrichment: 26
- Publish: 400

## Enrichment Backlog
- Remaining: 26
- embeddings: 0
- summaries: 25
- ai_relevance: 0
- importance: 1
- output_cleanup: 0

## Stage Timings (seconds)
- load_sources_and_state: 0.05
- ingestion: 27.58
- normalize: 0.22
- dedupe: 0.14
- llm_enrich: 51.59
- cluster: 0.28
- score: 0.05
- write_intermediate_outputs: 0.63
- publish: 1797.17
- persist_llm_cache: 0.29