# Pipeline Report

- Timestamp: 2026-11-29T03:19:44.612129Z
- Sources configured: 95
- Raw items: 3562
- Stories: 3531
- Clusters: 3500
- LLM: {'status': 'ok', 'calls': 125, 'ok': 125, 'errors': 0, 'skipped': 0, 'by_kind': {'ai_relevance': 45, 'importance': 31, 'output_cleanup': 23}, 'stages': {'enrichment': {'status': 'ok', 'calls': 26, 'ok': 26, 'errors': 0, 'skipped': 0, 'backlog': {'embeddings': {'before': 9, 'remaining': 0}, 'summaries': {'before': 27, 'remaining': 2}}}, 'publish': {'status': 'ok', 'calls': 99, 'ok': 99, 'errors': 0, 'skipped': 0, 'by_kind': {'ai_relevance': 45, 'importance': 31, 'output_cleanup': 23}, 'by_model': {'openai/gpt-4.1-mini': 99}, 'backlog': {'ai_relevance': {'before': 45, 'remaining': 0}, 'importance': {'before': 0, 'remaining': 0}, 'output_cleanup': {'before': 23, 'remaining': 0}}, 'backlog_remaining': 0}}, 'backlog': {'embeddings': {'before': 9, 'remaining': 0}, 'summaries': {'before': 27, 'remaining': 2}, 'ai_relevance': {'before': 45, 'remaining': 0}, 'importance': {'before': 0, 'remaining': 0}, 'output_cleanup': {'before': 23, 'remaining': 0}}, 'backlog_remaining': 2}

## LLM Calls
- Total: 125
- Enrichment: 26
- Publish: 99

## Enrichment Backlog
- Remaining: 2
- embeddings: 0
- summaries: 2
- ai_relevance: 0
- importance: 0
- output_cleanup: 0

## Stage Timings (seconds)
- load_sources_and_state: 0.04
- ingestion: 27.30
- normalize: 0.14
- dedupe: 0.10
- llm_enrich: 54.91
- cluster: 0.26
- score: 0.04
- write_intermediate_outputs: 0.46
- publish: 433.53
- persist_llm_cache: 0.28