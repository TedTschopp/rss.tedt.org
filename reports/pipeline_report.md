# Pipeline Report

- Timestamp: 2026-12-12T19:29:41.640345Z
- Sources configured: 95
- Raw items: 4763
- Stories: 4726
- Clusters: 4693
- LLM: {'status': 'degraded', 'calls': 461, 'ok': 459, 'errors': 2, 'skipped': 0, 'by_kind': {'ai_relevance': 197, 'importance': 188, 'output_cleanup': 50}, 'stages': {'enrichment': {'status': 'ok', 'calls': 26, 'ok': 26, 'errors': 0, 'skipped': 0, 'backlog': {'embeddings': {'before': 50, 'remaining': 0}, 'summaries': {'before': 50, 'remaining': 25}}}, 'publish': {'status': 'degraded', 'calls': 435, 'ok': 433, 'errors': 2, 'skipped': 0, 'by_kind': {'ai_relevance': 197, 'importance': 188, 'output_cleanup': 50}, 'by_model': {'openai/gpt-4.1-mini': 435}, 'backlog': {'ai_relevance': {'before': 197, 'remaining': 0}, 'importance': {'before': 0, 'remaining': 2}, 'output_cleanup': {'before': 50, 'remaining': 0}}, 'backlog_remaining': 2}}, 'backlog': {'embeddings': {'before': 50, 'remaining': 0}, 'summaries': {'before': 50, 'remaining': 25}, 'ai_relevance': {'before': 197, 'remaining': 0}, 'importance': {'before': 0, 'remaining': 2}, 'output_cleanup': {'before': 50, 'remaining': 0}}, 'backlog_remaining': 27}

## LLM Calls
- Total: 461
- Enrichment: 26
- Publish: 435

## Enrichment Backlog
- Remaining: 27
- embeddings: 0
- summaries: 25
- ai_relevance: 0
- importance: 2
- output_cleanup: 0

## Stage Timings (seconds)
- load_sources_and_state: 0.02
- ingestion: 27.65
- normalize: 0.13
- dedupe: 0.09
- llm_enrich: 36.36
- cluster: 0.20
- score: 0.04
- write_intermediate_outputs: 0.51
- publish: 2223.70
- persist_llm_cache: 0.24