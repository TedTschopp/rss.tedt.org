# Pipeline Report

- Timestamp: 2026-12-16T00:23:27.136730Z
- Sources configured: 95
- Raw items: 8715
- Stories: 5991
- Clusters: 5960
- LLM: {'status': 'degraded', 'calls': 469, 'ok': 467, 'errors': 2, 'skipped': 0, 'by_kind': {'ai_relevance': 200, 'importance': 193, 'output_cleanup': 50}, 'stages': {'enrichment': {'status': 'ok', 'calls': 26, 'ok': 26, 'errors': 0, 'skipped': 0, 'backlog': {'embeddings': {'before': 50, 'remaining': 0}, 'summaries': {'before': 50, 'remaining': 25}}}, 'publish': {'status': 'degraded', 'calls': 443, 'ok': 441, 'errors': 2, 'skipped': 0, 'by_kind': {'ai_relevance': 200, 'importance': 193, 'output_cleanup': 50}, 'by_model': {'openai/gpt-4.1-mini': 443}, 'backlog': {'ai_relevance': {'before': 200, 'remaining': 0}, 'importance': {'before': 0, 'remaining': 2}, 'output_cleanup': {'before': 50, 'remaining': 0}}, 'backlog_remaining': 2}}, 'backlog': {'embeddings': {'before': 50, 'remaining': 0}, 'summaries': {'before': 50, 'remaining': 25}, 'ai_relevance': {'before': 200, 'remaining': 0}, 'importance': {'before': 0, 'remaining': 2}, 'output_cleanup': {'before': 50, 'remaining': 0}}, 'backlog_remaining': 27}

## LLM Calls
- Total: 469
- Enrichment: 26
- Publish: 443

## Enrichment Backlog
- Remaining: 27
- embeddings: 0
- summaries: 25
- ai_relevance: 0
- importance: 2
- output_cleanup: 0

## Stage Timings (seconds)
- load_sources_and_state: 0.02
- ingestion: 27.26
- normalize: 0.27
- dedupe: 0.14
- llm_enrich: 42.71
- cluster: 0.19
- score: 0.04
- write_intermediate_outputs: 0.78
- publish: 2285.15
- persist_llm_cache: 0.23