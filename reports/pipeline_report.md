# Pipeline Report

- Timestamp: 2026-12-22T15:49:33.929502Z
- Sources configured: 95
- Raw items: 5397
- Stories: 5340
- Clusters: 5307
- LLM: {'status': 'ok', 'calls': 157, 'ok': 157, 'errors': 0, 'skipped': 0, 'by_kind': {'ai_relevance': 67, 'importance': 59, 'output_cleanup': 20}, 'stages': {'enrichment': {'status': 'ok', 'calls': 11, 'ok': 11, 'errors': 0, 'skipped': 0, 'backlog': {'embeddings': {'before': 20, 'remaining': 0}, 'summaries': {'before': 20, 'remaining': 10}}}, 'publish': {'status': 'ok', 'calls': 146, 'ok': 146, 'errors': 0, 'skipped': 0, 'by_kind': {'ai_relevance': 67, 'importance': 59, 'output_cleanup': 20}, 'by_model': {'openai/gpt-6-luna': 146}, 'backlog': {'ai_relevance': {'before': 67, 'remaining': 0}, 'importance': {'before': 0, 'remaining': 0}, 'output_cleanup': {'before': 20, 'remaining': 0}}, 'backlog_remaining': 0}}, 'backlog': {'embeddings': {'before': 20, 'remaining': 0}, 'summaries': {'before': 20, 'remaining': 10}, 'ai_relevance': {'before': 67, 'remaining': 0}, 'importance': {'before': 0, 'remaining': 0}, 'output_cleanup': {'before': 20, 'remaining': 0}}, 'backlog_remaining': 10}

## LLM Calls
- Total: 157
- Enrichment: 11
- Publish: 146

## Enrichment Backlog
- Remaining: 10
- embeddings: 0
- summaries: 10
- ai_relevance: 0
- importance: 0
- output_cleanup: 0

## Stage Timings (seconds)
- load_sources_and_state: 0.03
- ingestion: 26.62
- normalize: 0.17
- dedupe: 0.11
- llm_enrich: 19.73
- cluster: 0.22
- score: 0.03
- write_intermediate_outputs: 0.50
- publish: 380.62
- persist_llm_cache: 0.20