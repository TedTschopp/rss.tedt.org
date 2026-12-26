# Pipeline Report

- Timestamp: 2026-12-26T10:47:35.794344Z
- Sources configured: 95
- Raw items: 3786
- Stories: 3752
- Clusters: 3720
- LLM: {'status': 'ok', 'calls': 334, 'ok': 334, 'errors': 0, 'skipped': 0, 'by_kind': {'ai_relevance': 146, 'importance': 112, 'output_cleanup': 50}, 'stages': {'enrichment': {'status': 'ok', 'calls': 26, 'ok': 26, 'errors': 0, 'skipped': 0, 'backlog': {'embeddings': {'before': 50, 'remaining': 0}, 'summaries': {'before': 50, 'remaining': 25}}}, 'publish': {'status': 'ok', 'calls': 308, 'ok': 308, 'errors': 0, 'skipped': 0, 'by_kind': {'ai_relevance': 146, 'importance': 112, 'output_cleanup': 50}, 'by_model': {'openai/gpt-6-luna': 308}, 'backlog': {'ai_relevance': {'before': 146, 'remaining': 0}, 'importance': {'before': 0, 'remaining': 0}, 'output_cleanup': {'before': 50, 'remaining': 0}}, 'backlog_remaining': 0}}, 'backlog': {'embeddings': {'before': 50, 'remaining': 0}, 'summaries': {'before': 50, 'remaining': 25}, 'ai_relevance': {'before': 146, 'remaining': 0}, 'importance': {'before': 0, 'remaining': 0}, 'output_cleanup': {'before': 50, 'remaining': 0}}, 'backlog_remaining': 25}

## LLM Calls
- Total: 334
- Enrichment: 26
- Publish: 308

## Enrichment Backlog
- Remaining: 25
- embeddings: 0
- summaries: 25
- ai_relevance: 0
- importance: 0
- output_cleanup: 0

## Stage Timings (seconds)
- load_sources_and_state: 0.02
- ingestion: 27.68
- normalize: 0.08
- dedupe: 0.07
- llm_enrich: 37.43
- cluster: 0.18
- score: 0.02
- write_intermediate_outputs: 0.37
- publish: 730.29
- persist_llm_cache: 0.20