# Pipeline Report

- Timestamp: 2026-12-20T20:01:09.114381Z
- Sources configured: 95
- Raw items: 4011
- Stories: 3954
- Clusters: 3922
- LLM: {'status': 'ok', 'calls': 147, 'ok': 147, 'errors': 0, 'skipped': 0, 'by_kind': {'ai_relevance': 65, 'importance': 51, 'output_cleanup': 20}, 'stages': {'enrichment': {'status': 'ok', 'calls': 11, 'ok': 11, 'errors': 0, 'skipped': 0, 'backlog': {'embeddings': {'before': 20, 'remaining': 0}, 'summaries': {'before': 20, 'remaining': 10}}}, 'publish': {'status': 'ok', 'calls': 136, 'ok': 136, 'errors': 0, 'skipped': 0, 'by_kind': {'ai_relevance': 65, 'importance': 51, 'output_cleanup': 20}, 'by_model': {'openai/gpt-6-luna': 136}, 'backlog': {'ai_relevance': {'before': 65, 'remaining': 0}, 'importance': {'before': 0, 'remaining': 0}, 'output_cleanup': {'before': 20, 'remaining': 0}}, 'backlog_remaining': 0}}, 'backlog': {'embeddings': {'before': 20, 'remaining': 0}, 'summaries': {'before': 20, 'remaining': 10}, 'ai_relevance': {'before': 65, 'remaining': 0}, 'importance': {'before': 0, 'remaining': 0}, 'output_cleanup': {'before': 20, 'remaining': 0}}, 'backlog_remaining': 10}

## LLM Calls
- Total: 147
- Enrichment: 11
- Publish: 136

## Enrichment Backlog
- Remaining: 10
- embeddings: 0
- summaries: 10
- ai_relevance: 0
- importance: 0
- output_cleanup: 0

## Stage Timings (seconds)
- load_sources_and_state: 0.03
- ingestion: 26.49
- normalize: 0.11
- dedupe: 0.08
- llm_enrich: 16.84
- cluster: 0.22
- score: 0.03
- write_intermediate_outputs: 0.36
- publish: 302.25
- persist_llm_cache: 0.19