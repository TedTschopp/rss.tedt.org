# Pipeline Report

- Timestamp: 2026-12-12T23:59:26.415695Z
- Sources configured: 95
- Raw items: 3754
- Stories: 3720
- Clusters: 3689
- LLM: {'status': 'ok', 'calls': 122, 'ok': 122, 'errors': 0, 'skipped': 0, 'by_kind': {'ai_relevance': 55, 'importance': 36, 'output_cleanup': 20}, 'stages': {'enrichment': {'status': 'ok', 'calls': 11, 'ok': 11, 'errors': 0, 'skipped': 0, 'backlog': {'embeddings': {'before': 19, 'remaining': 0}, 'summaries': {'before': 20, 'remaining': 10}}}, 'publish': {'status': 'ok', 'calls': 111, 'ok': 111, 'errors': 0, 'skipped': 0, 'by_kind': {'ai_relevance': 55, 'importance': 36, 'output_cleanup': 20}, 'by_model': {'openai/gpt-4.1-mini': 111}, 'backlog': {'ai_relevance': {'before': 55, 'remaining': 0}, 'importance': {'before': 0, 'remaining': 0}, 'output_cleanup': {'before': 20, 'remaining': 0}}, 'backlog_remaining': 0}}, 'backlog': {'embeddings': {'before': 19, 'remaining': 0}, 'summaries': {'before': 20, 'remaining': 10}, 'ai_relevance': {'before': 55, 'remaining': 0}, 'importance': {'before': 0, 'remaining': 0}, 'output_cleanup': {'before': 20, 'remaining': 0}}, 'backlog_remaining': 10}

## LLM Calls
- Total: 122
- Enrichment: 11
- Publish: 111

## Enrichment Backlog
- Remaining: 10
- embeddings: 0
- summaries: 10
- ai_relevance: 0
- importance: 0
- output_cleanup: 0

## Stage Timings (seconds)
- load_sources_and_state: 0.04
- ingestion: 27.43
- normalize: 0.16
- dedupe: 0.11
- llm_enrich: 18.82
- cluster: 0.26
- score: 0.05
- write_intermediate_outputs: 0.49
- publish: 430.70
- persist_llm_cache: 0.27