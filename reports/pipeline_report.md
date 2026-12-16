# Pipeline Report

- Timestamp: 2026-12-16T03:46:30.694988Z
- Sources configured: 95
- Raw items: 3907
- Stories: 3866
- Clusters: 3835
- LLM: {'status': 'degraded', 'calls': 130, 'ok': 128, 'errors': 2, 'skipped': 0, 'by_kind': {'ai_relevance': 61, 'importance': 39, 'output_cleanup': 19}, 'stages': {'enrichment': {'status': 'ok', 'calls': 11, 'ok': 11, 'errors': 0, 'skipped': 0, 'backlog': {'embeddings': {'before': 20, 'remaining': 0}, 'summaries': {'before': 20, 'remaining': 10}}}, 'publish': {'status': 'degraded', 'calls': 119, 'ok': 117, 'errors': 2, 'skipped': 0, 'by_kind': {'ai_relevance': 61, 'importance': 39, 'output_cleanup': 19}, 'by_model': {'openai/gpt-4.1-mini': 119}, 'backlog': {'ai_relevance': {'before': 61, 'remaining': 0}, 'importance': {'before': 0, 'remaining': 2}, 'output_cleanup': {'before': 19, 'remaining': 0}}, 'backlog_remaining': 2}}, 'backlog': {'embeddings': {'before': 20, 'remaining': 0}, 'summaries': {'before': 20, 'remaining': 10}, 'ai_relevance': {'before': 61, 'remaining': 0}, 'importance': {'before': 0, 'remaining': 2}, 'output_cleanup': {'before': 19, 'remaining': 0}}, 'backlog_remaining': 12}

## LLM Calls
- Total: 130
- Enrichment: 11
- Publish: 119

## Enrichment Backlog
- Remaining: 12
- embeddings: 0
- summaries: 10
- ai_relevance: 0
- importance: 2
- output_cleanup: 0

## Stage Timings (seconds)
- load_sources_and_state: 0.04
- ingestion: 27.09
- normalize: 0.17
- dedupe: 0.12
- llm_enrich: 16.55
- cluster: 0.29
- score: 0.04
- write_intermediate_outputs: 0.51
- publish: 566.67
- persist_llm_cache: 0.28