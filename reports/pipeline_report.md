# Pipeline Report

- Timestamp: 2026-12-12T01:36:13.887351Z
- Sources configured: 95
- Raw items: 4343
- Stories: 4304
- Clusters: 4269
- LLM: {'status': 'ok', 'calls': 132, 'ok': 132, 'errors': 0, 'skipped': 0, 'by_kind': {'ai_relevance': 66, 'importance': 36, 'output_cleanup': 19}, 'stages': {'enrichment': {'status': 'ok', 'calls': 11, 'ok': 11, 'errors': 0, 'skipped': 0, 'backlog': {'embeddings': {'before': 20, 'remaining': 0}, 'summaries': {'before': 20, 'remaining': 10}}}, 'publish': {'status': 'ok', 'calls': 121, 'ok': 121, 'errors': 0, 'skipped': 0, 'by_kind': {'ai_relevance': 66, 'importance': 36, 'output_cleanup': 19}, 'by_model': {'openai/gpt-4.1-mini': 121}, 'backlog': {'ai_relevance': {'before': 66, 'remaining': 0}, 'importance': {'before': 0, 'remaining': 0}, 'output_cleanup': {'before': 19, 'remaining': 0}}, 'backlog_remaining': 0}}, 'backlog': {'embeddings': {'before': 20, 'remaining': 0}, 'summaries': {'before': 20, 'remaining': 10}, 'ai_relevance': {'before': 66, 'remaining': 0}, 'importance': {'before': 0, 'remaining': 0}, 'output_cleanup': {'before': 19, 'remaining': 0}}, 'backlog_remaining': 10}

## LLM Calls
- Total: 132
- Enrichment: 11
- Publish: 121

## Enrichment Backlog
- Remaining: 10
- embeddings: 0
- summaries: 10
- ai_relevance: 0
- importance: 0
- output_cleanup: 0

## Stage Timings (seconds)
- load_sources_and_state: 0.02
- ingestion: 27.29
- normalize: 0.10
- dedupe: 0.08
- llm_enrich: 26.29
- cluster: 0.19
- score: 0.03
- write_intermediate_outputs: 0.41
- publish: 465.75
- persist_llm_cache: 0.24