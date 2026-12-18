# Pipeline Report

- Timestamp: 2026-12-18T04:35:15.936661Z
- Sources configured: 95
- Raw items: 4549
- Stories: 4512
- Clusters: 4482
- LLM: {'status': 'ok', 'calls': 140, 'ok': 140, 'errors': 0, 'skipped': 0, 'by_kind': {'ai_relevance': 66, 'importance': 43, 'output_cleanup': 20}, 'stages': {'enrichment': {'status': 'ok', 'calls': 11, 'ok': 11, 'errors': 0, 'skipped': 0, 'backlog': {'embeddings': {'before': 20, 'remaining': 0}, 'summaries': {'before': 20, 'remaining': 10}}}, 'publish': {'status': 'ok', 'calls': 129, 'ok': 129, 'errors': 0, 'skipped': 0, 'by_kind': {'ai_relevance': 66, 'importance': 43, 'output_cleanup': 20}, 'by_model': {'openai/gpt-4.1-mini': 129}, 'backlog': {'ai_relevance': {'before': 66, 'remaining': 0}, 'importance': {'before': 1, 'remaining': 0}, 'output_cleanup': {'before': 20, 'remaining': 0}}, 'backlog_remaining': 0}}, 'backlog': {'embeddings': {'before': 20, 'remaining': 0}, 'summaries': {'before': 20, 'remaining': 10}, 'ai_relevance': {'before': 66, 'remaining': 0}, 'importance': {'before': 1, 'remaining': 0}, 'output_cleanup': {'before': 20, 'remaining': 0}}, 'backlog_remaining': 10}

## LLM Calls
- Total: 140
- Enrichment: 11
- Publish: 129

## Enrichment Backlog
- Remaining: 10
- embeddings: 0
- summaries: 10
- ai_relevance: 0
- importance: 0
- output_cleanup: 0

## Stage Timings (seconds)
- load_sources_and_state: 0.03
- ingestion: 27.23
- normalize: 0.14
- dedupe: 0.11
- llm_enrich: 19.21
- cluster: 0.24
- score: 0.04
- write_intermediate_outputs: 0.59
- publish: 557.11
- persist_llm_cache: 0.27