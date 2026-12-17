# Pipeline Report

- Timestamp: 2026-12-17T11:03:28.259111Z
- Sources configured: 95
- Raw items: 6621
- Stories: 5299
- Clusters: 5271
- LLM: {'status': 'degraded', 'calls': 462, 'ok': 461, 'errors': 1, 'skipped': 0, 'by_kind': {'ai_relevance': 193, 'importance': 193, 'output_cleanup': 50}, 'stages': {'enrichment': {'status': 'ok', 'calls': 26, 'ok': 26, 'errors': 0, 'skipped': 0, 'backlog': {'embeddings': {'before': 50, 'remaining': 0}, 'summaries': {'before': 50, 'remaining': 25}}}, 'publish': {'status': 'degraded', 'calls': 436, 'ok': 435, 'errors': 1, 'skipped': 0, 'by_kind': {'ai_relevance': 193, 'importance': 193, 'output_cleanup': 50}, 'by_model': {'openai/gpt-4.1-mini': 436}, 'backlog': {'ai_relevance': {'before': 193, 'remaining': 0}, 'importance': {'before': 0, 'remaining': 1}, 'output_cleanup': {'before': 50, 'remaining': 0}}, 'backlog_remaining': 1}}, 'backlog': {'embeddings': {'before': 50, 'remaining': 0}, 'summaries': {'before': 50, 'remaining': 25}, 'ai_relevance': {'before': 193, 'remaining': 0}, 'importance': {'before': 0, 'remaining': 1}, 'output_cleanup': {'before': 50, 'remaining': 0}}, 'backlog_remaining': 26}

## LLM Calls
- Total: 462
- Enrichment: 26
- Publish: 436

## Enrichment Backlog
- Remaining: 26
- embeddings: 0
- summaries: 25
- ai_relevance: 0
- importance: 1
- output_cleanup: 0

## Stage Timings (seconds)
- load_sources_and_state: 0.04
- ingestion: 27.11
- normalize: 0.32
- dedupe: 0.18
- llm_enrich: 50.09
- cluster: 0.28
- score: 0.05
- write_intermediate_outputs: 0.74
- publish: 2288.03
- persist_llm_cache: 0.27