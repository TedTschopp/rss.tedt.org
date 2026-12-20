# Pipeline Report

- Timestamp: 2026-12-20T09:51:49.813243Z
- Sources configured: 95
- Raw items: 3925
- Stories: 3891
- Clusters: 3856
- LLM: {'status': 'ok', 'calls': 187, 'ok': 187, 'errors': 0, 'skipped': 0, 'by_kind': {'ai_relevance': 71, 'importance': 40, 'output_cleanup': 50}, 'stages': {'enrichment': {'status': 'ok', 'calls': 26, 'ok': 26, 'errors': 0, 'skipped': 0, 'backlog': {'embeddings': {'before': 50, 'remaining': 0}, 'summaries': {'before': 50, 'remaining': 26}}}, 'publish': {'status': 'ok', 'calls': 161, 'ok': 161, 'errors': 0, 'skipped': 0, 'by_kind': {'ai_relevance': 71, 'importance': 40, 'output_cleanup': 50}, 'by_model': {'openai/gpt-6-luna': 161}, 'backlog': {'ai_relevance': {'before': 71, 'remaining': 0}, 'importance': {'before': 0, 'remaining': 0}, 'output_cleanup': {'before': 50, 'remaining': 0}}, 'backlog_remaining': 0}}, 'backlog': {'embeddings': {'before': 50, 'remaining': 0}, 'summaries': {'before': 50, 'remaining': 26}, 'ai_relevance': {'before': 71, 'remaining': 0}, 'importance': {'before': 0, 'remaining': 0}, 'output_cleanup': {'before': 50, 'remaining': 0}}, 'backlog_remaining': 26}

## LLM Calls
- Total: 187
- Enrichment: 26
- Publish: 161

## Enrichment Backlog
- Remaining: 26
- embeddings: 0
- summaries: 26
- ai_relevance: 0
- importance: 0
- output_cleanup: 0

## Stage Timings (seconds)
- load_sources_and_state: 0.03
- ingestion: 26.87
- normalize: 0.13
- dedupe: 0.10
- llm_enrich: 35.18
- cluster: 0.27
- score: 0.04
- write_intermediate_outputs: 0.57
- publish: 358.22
- persist_llm_cache: 0.34