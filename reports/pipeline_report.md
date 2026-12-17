# Pipeline Report

- Timestamp: 2026-12-17T05:12:50.314955Z
- Sources configured: 95
- Raw items: 4576
- Stories: 4532
- Clusters: 4502
- LLM: {'status': 'ok', 'calls': 163, 'ok': 163, 'errors': 0, 'skipped': 0, 'by_kind': {'ai_relevance': 73, 'importance': 59, 'output_cleanup': 20}, 'stages': {'enrichment': {'status': 'ok', 'calls': 11, 'ok': 11, 'errors': 0, 'skipped': 0, 'backlog': {'embeddings': {'before': 20, 'remaining': 0}, 'summaries': {'before': 20, 'remaining': 10}}}, 'publish': {'status': 'ok', 'calls': 152, 'ok': 152, 'errors': 0, 'skipped': 0, 'by_kind': {'ai_relevance': 73, 'importance': 59, 'output_cleanup': 20}, 'by_model': {'openai/gpt-4.1-mini': 152}, 'backlog': {'ai_relevance': {'before': 73, 'remaining': 0}, 'importance': {'before': 0, 'remaining': 0}, 'output_cleanup': {'before': 20, 'remaining': 0}}, 'backlog_remaining': 0}}, 'backlog': {'embeddings': {'before': 20, 'remaining': 0}, 'summaries': {'before': 20, 'remaining': 10}, 'ai_relevance': {'before': 73, 'remaining': 0}, 'importance': {'before': 0, 'remaining': 0}, 'output_cleanup': {'before': 20, 'remaining': 0}}, 'backlog_remaining': 10}

## LLM Calls
- Total: 163
- Enrichment: 11
- Publish: 152

## Enrichment Backlog
- Remaining: 10
- embeddings: 0
- summaries: 10
- ai_relevance: 0
- importance: 0
- output_cleanup: 0

## Stage Timings (seconds)
- load_sources_and_state: 0.03
- ingestion: 27.85
- normalize: 0.17
- dedupe: 0.12
- llm_enrich: 20.62
- cluster: 0.27
- score: 0.05
- write_intermediate_outputs: 0.68
- publish: 558.81
- persist_llm_cache: 0.33