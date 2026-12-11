# Pipeline Report

- Timestamp: 2026-12-11T08:20:38.558762Z
- Sources configured: 95
- Raw items: 6416
- Stories: 5050
- Clusters: 5018
- LLM: {'status': 'degraded', 'calls': 187, 'ok': 186, 'errors': 1, 'skipped': 0, 'by_kind': {'ai_relevance': 78, 'importance': 78, 'output_cleanup': 20}, 'stages': {'enrichment': {'status': 'ok', 'calls': 11, 'ok': 11, 'errors': 0, 'skipped': 0, 'backlog': {'embeddings': {'before': 20, 'remaining': 0}, 'summaries': {'before': 20, 'remaining': 10}}}, 'publish': {'status': 'degraded', 'calls': 176, 'ok': 175, 'errors': 1, 'skipped': 0, 'by_kind': {'ai_relevance': 78, 'importance': 78, 'output_cleanup': 20}, 'by_model': {'openai/gpt-4.1-mini': 176}, 'backlog': {'ai_relevance': {'before': 78, 'remaining': 0}, 'importance': {'before': 0, 'remaining': 1}, 'output_cleanup': {'before': 20, 'remaining': 0}}, 'backlog_remaining': 1}}, 'backlog': {'embeddings': {'before': 20, 'remaining': 0}, 'summaries': {'before': 20, 'remaining': 10}, 'ai_relevance': {'before': 78, 'remaining': 0}, 'importance': {'before': 0, 'remaining': 1}, 'output_cleanup': {'before': 20, 'remaining': 0}}, 'backlog_remaining': 11}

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
- load_sources_and_state: 0.02
- ingestion: 27.70
- normalize: 0.19
- dedupe: 0.12
- llm_enrich: 25.15
- cluster: 0.19
- score: 0.04
- write_intermediate_outputs: 0.63
- publish: 961.88
- persist_llm_cache: 0.24