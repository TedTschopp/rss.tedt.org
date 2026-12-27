# Pipeline Report

- Timestamp: 2026-12-27T10:54:34.728952Z
- Sources configured: 95
- Raw items: 3814
- Stories: 3760
- Clusters: 3729
- LLM: {'status': 'ok', 'calls': 291, 'ok': 291, 'errors': 0, 'skipped': 0, 'by_kind': {'ai_relevance': 119, 'importance': 99, 'output_cleanup': 47}, 'stages': {'enrichment': {'status': 'ok', 'calls': 26, 'ok': 26, 'errors': 0, 'skipped': 0, 'backlog': {'embeddings': {'before': 50, 'remaining': 0}, 'summaries': {'before': 50, 'remaining': 25}}}, 'publish': {'status': 'ok', 'calls': 265, 'ok': 265, 'errors': 0, 'skipped': 0, 'by_kind': {'ai_relevance': 119, 'importance': 99, 'output_cleanup': 47}, 'by_model': {'openai/gpt-6-luna': 265}, 'backlog': {'ai_relevance': {'before': 119, 'remaining': 0}, 'importance': {'before': 0, 'remaining': 0}, 'output_cleanup': {'before': 47, 'remaining': 0}}, 'backlog_remaining': 0}}, 'backlog': {'embeddings': {'before': 50, 'remaining': 0}, 'summaries': {'before': 50, 'remaining': 25}, 'ai_relevance': {'before': 119, 'remaining': 0}, 'importance': {'before': 0, 'remaining': 0}, 'output_cleanup': {'before': 47, 'remaining': 0}}, 'backlog_remaining': 25}

## LLM Calls
- Total: 291
- Enrichment: 26
- Publish: 265

## Enrichment Backlog
- Remaining: 25
- embeddings: 0
- summaries: 25
- ai_relevance: 0
- importance: 0
- output_cleanup: 0

## Stage Timings (seconds)
- load_sources_and_state: 0.03
- ingestion: 26.74
- normalize: 0.10
- dedupe: 0.08
- llm_enrich: 38.52
- cluster: 0.21
- score: 0.02
- write_intermediate_outputs: 0.34
- publish: 600.12
- persist_llm_cache: 0.20