# Pipeline Report

- Timestamp: 2027-01-01T11:57:48.149551Z
- Sources configured: 95
- Raw items: 3698
- Stories: 3665
- Clusters: 3632
- LLM: {'status': 'ok', 'calls': 368, 'ok': 368, 'errors': 0, 'skipped': 0, 'by_kind': {'ai_relevance': 167, 'importance': 125, 'output_cleanup': 50}, 'stages': {'enrichment': {'status': 'ok', 'calls': 26, 'ok': 26, 'errors': 0, 'skipped': 0, 'backlog': {'embeddings': {'before': 49, 'remaining': 0}, 'summaries': {'before': 49, 'remaining': 24}}}, 'publish': {'status': 'ok', 'calls': 342, 'ok': 342, 'errors': 0, 'skipped': 0, 'by_kind': {'ai_relevance': 167, 'importance': 125, 'output_cleanup': 50}, 'by_model': {'openai/gpt-6-luna': 342}, 'backlog': {'ai_relevance': {'before': 167, 'remaining': 0}, 'importance': {'before': 0, 'remaining': 0}, 'output_cleanup': {'before': 50, 'remaining': 0}}, 'backlog_remaining': 0}}, 'backlog': {'embeddings': {'before': 49, 'remaining': 0}, 'summaries': {'before': 49, 'remaining': 24}, 'ai_relevance': {'before': 167, 'remaining': 0}, 'importance': {'before': 0, 'remaining': 0}, 'output_cleanup': {'before': 50, 'remaining': 0}}, 'backlog_remaining': 24}

## LLM Calls
- Total: 368
- Enrichment: 26
- Publish: 342

## Enrichment Backlog
- Remaining: 24
- embeddings: 0
- summaries: 24
- ai_relevance: 0
- importance: 0
- output_cleanup: 0

## Stage Timings (seconds)
- load_sources_and_state: 0.02
- ingestion: 27.17
- normalize: 0.08
- dedupe: 0.07
- llm_enrich: 34.58
- cluster: 0.17
- score: 0.03
- write_intermediate_outputs: 0.39
- publish: 720.17
- persist_llm_cache: 0.23