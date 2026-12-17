# Pipeline Report

- Timestamp: 2026-12-17T20:42:55.425574Z
- Sources configured: 95
- Raw items: 4857
- Stories: 4816
- Clusters: 4788
- LLM: {'status': 'degraded', 'calls': 169, 'ok': 164, 'errors': 5, 'skipped': 0, 'by_kind': {'ai_relevance': 76, 'importance': 62, 'output_cleanup': 20}, 'stages': {'enrichment': {'status': 'ok', 'calls': 11, 'ok': 11, 'errors': 0, 'skipped': 0, 'backlog': {'embeddings': {'before': 20, 'remaining': 0}, 'summaries': {'before': 19, 'remaining': 9}}}, 'publish': {'status': 'degraded', 'calls': 158, 'ok': 153, 'errors': 5, 'skipped': 0, 'by_kind': {'ai_relevance': 76, 'importance': 62, 'output_cleanup': 20}, 'by_model': {'openai/gpt-4.1-mini': 158}, 'backlog': {'ai_relevance': {'before': 76, 'remaining': 0}, 'importance': {'before': 0, 'remaining': 5}, 'output_cleanup': {'before': 20, 'remaining': 0}}, 'backlog_remaining': 5}}, 'backlog': {'embeddings': {'before': 20, 'remaining': 0}, 'summaries': {'before': 19, 'remaining': 9}, 'ai_relevance': {'before': 76, 'remaining': 0}, 'importance': {'before': 0, 'remaining': 5}, 'output_cleanup': {'before': 20, 'remaining': 0}}, 'backlog_remaining': 14}

## LLM Calls
- Total: 169
- Enrichment: 11
- Publish: 158

## Enrichment Backlog
- Remaining: 14
- embeddings: 0
- summaries: 9
- ai_relevance: 0
- importance: 5
- output_cleanup: 0

## Stage Timings (seconds)
- load_sources_and_state: 0.05
- ingestion: 27.75
- normalize: 0.21
- dedupe: 0.14
- llm_enrich: 22.21
- cluster: 0.30
- score: 0.04
- write_intermediate_outputs: 0.65
- publish: 912.70
- persist_llm_cache: 0.29