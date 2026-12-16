# Pipeline Report

- Timestamp: 2026-12-16T19:01:07.638605Z
- Sources configured: 95
- Raw items: 4776
- Stories: 4734
- Clusters: 4703
- LLM: {'status': 'degraded', 'calls': 168, 'ok': 167, 'errors': 1, 'skipped': 0, 'by_kind': {'ai_relevance': 76, 'importance': 62, 'output_cleanup': 19}, 'stages': {'enrichment': {'status': 'ok', 'calls': 11, 'ok': 11, 'errors': 0, 'skipped': 0, 'backlog': {'embeddings': {'before': 19, 'remaining': 0}, 'summaries': {'before': 20, 'remaining': 10}}}, 'publish': {'status': 'degraded', 'calls': 157, 'ok': 156, 'errors': 1, 'skipped': 0, 'by_kind': {'ai_relevance': 76, 'importance': 62, 'output_cleanup': 19}, 'by_model': {'openai/gpt-4.1-mini': 157}, 'backlog': {'ai_relevance': {'before': 76, 'remaining': 0}, 'importance': {'before': 0, 'remaining': 1}, 'output_cleanup': {'before': 19, 'remaining': 0}}, 'backlog_remaining': 1}}, 'backlog': {'embeddings': {'before': 19, 'remaining': 0}, 'summaries': {'before': 20, 'remaining': 10}, 'ai_relevance': {'before': 76, 'remaining': 0}, 'importance': {'before': 0, 'remaining': 1}, 'output_cleanup': {'before': 19, 'remaining': 0}}, 'backlog_remaining': 11}

## LLM Calls
- Total: 168
- Enrichment: 11
- Publish: 157

## Enrichment Backlog
- Remaining: 11
- embeddings: 0
- summaries: 10
- ai_relevance: 0
- importance: 1
- output_cleanup: 0

## Stage Timings (seconds)
- load_sources_and_state: 0.02
- ingestion: 28.19
- normalize: 0.11
- dedupe: 0.08
- llm_enrich: 17.80
- cluster: 0.18
- score: 0.03
- write_intermediate_outputs: 0.44
- publish: 797.30
- persist_llm_cache: 0.23