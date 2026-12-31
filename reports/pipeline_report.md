# Pipeline Report

- Timestamp: 2026-12-31T05:37:05.325823Z
- Sources configured: 95
- Raw items: 4599
- Stories: 4565
- Clusters: 4527
- LLM: {'status': 'degraded', 'calls': 187, 'ok': 186, 'errors': 1, 'skipped': 0, 'by_kind': {'ai_relevance': 79, 'importance': 77, 'output_cleanup': 20}, 'stages': {'enrichment': {'status': 'ok', 'calls': 11, 'ok': 11, 'errors': 0, 'skipped': 0, 'backlog': {'embeddings': {'before': 20, 'remaining': 0}, 'summaries': {'before': 20, 'remaining': 10}}}, 'publish': {'status': 'degraded', 'calls': 176, 'ok': 175, 'errors': 1, 'skipped': 0, 'by_kind': {'ai_relevance': 79, 'importance': 77, 'output_cleanup': 20}, 'by_model': {'openai/gpt-6-luna': 176}, 'backlog': {'ai_relevance': {'before': 79, 'remaining': 0}, 'importance': {'before': 0, 'remaining': 1}, 'output_cleanup': {'before': 20, 'remaining': 0}}, 'backlog_remaining': 1}}, 'backlog': {'embeddings': {'before': 20, 'remaining': 0}, 'summaries': {'before': 20, 'remaining': 10}, 'ai_relevance': {'before': 79, 'remaining': 0}, 'importance': {'before': 0, 'remaining': 1}, 'output_cleanup': {'before': 20, 'remaining': 0}}, 'backlog_remaining': 11}

## LLM Calls
- Total: 187
- Enrichment: 11
- Publish: 176

## Enrichment Backlog
- Remaining: 11
- embeddings: 0
- summaries: 10
- ai_relevance: 0
- importance: 1
- output_cleanup: 0

## Stage Timings (seconds)
- load_sources_and_state: 0.04
- ingestion: 26.87
- normalize: 0.21
- dedupe: 0.13
- llm_enrich: 16.59
- cluster: 0.28
- score: 0.05
- write_intermediate_outputs: 0.60
- publish: 451.05
- persist_llm_cache: 0.29