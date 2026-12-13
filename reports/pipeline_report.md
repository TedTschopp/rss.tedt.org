# Pipeline Report

- Timestamp: 2026-12-13T18:43:32.159936Z
- Sources configured: 95
- Raw items: 4446
- Stories: 4410
- Clusters: 4378
- LLM: {'status': 'ok', 'calls': 273, 'ok': 273, 'errors': 0, 'skipped': 0, 'by_kind': {'ai_relevance': 115, 'importance': 82, 'output_cleanup': 50}, 'stages': {'enrichment': {'status': 'ok', 'calls': 26, 'ok': 26, 'errors': 0, 'skipped': 0, 'backlog': {'embeddings': {'before': 49, 'remaining': 0}, 'summaries': {'before': 50, 'remaining': 25}}}, 'publish': {'status': 'ok', 'calls': 247, 'ok': 247, 'errors': 0, 'skipped': 0, 'by_kind': {'ai_relevance': 115, 'importance': 82, 'output_cleanup': 50}, 'by_model': {'openai/gpt-4.1-mini': 247}, 'backlog': {'ai_relevance': {'before': 115, 'remaining': 0}, 'importance': {'before': 0, 'remaining': 0}, 'output_cleanup': {'before': 50, 'remaining': 0}}, 'backlog_remaining': 0}}, 'backlog': {'embeddings': {'before': 49, 'remaining': 0}, 'summaries': {'before': 50, 'remaining': 25}, 'ai_relevance': {'before': 115, 'remaining': 0}, 'importance': {'before': 0, 'remaining': 0}, 'output_cleanup': {'before': 50, 'remaining': 0}}, 'backlog_remaining': 25}

## LLM Calls
- Total: 273
- Enrichment: 26
- Publish: 247

## Enrichment Backlog
- Remaining: 25
- embeddings: 0
- summaries: 25
- ai_relevance: 0
- importance: 0
- output_cleanup: 0

## Stage Timings (seconds)
- load_sources_and_state: 0.03
- ingestion: 27.58
- normalize: 0.15
- dedupe: 0.11
- llm_enrich: 45.42
- cluster: 0.25
- score: 0.04
- write_intermediate_outputs: 0.63
- publish: 1341.61
- persist_llm_cache: 0.33