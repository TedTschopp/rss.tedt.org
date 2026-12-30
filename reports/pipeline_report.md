# Pipeline Report

- Timestamp: 2026-12-30T16:02:44.802558Z
- Sources configured: 95
- Raw items: 4707
- Stories: 4673
- Clusters: 4638
- LLM: {'status': 'ok', 'calls': 150, 'ok': 150, 'errors': 0, 'skipped': 0, 'by_kind': {'ai_relevance': 69, 'importance': 50, 'output_cleanup': 20}, 'stages': {'enrichment': {'status': 'ok', 'calls': 11, 'ok': 11, 'errors': 0, 'skipped': 0, 'backlog': {'embeddings': {'before': 20, 'remaining': 0}, 'summaries': {'before': 20, 'remaining': 10}}}, 'publish': {'status': 'ok', 'calls': 139, 'ok': 139, 'errors': 0, 'skipped': 0, 'by_kind': {'ai_relevance': 69, 'importance': 50, 'output_cleanup': 20}, 'by_model': {'openai/gpt-6-luna': 139}, 'backlog': {'ai_relevance': {'before': 69, 'remaining': 0}, 'importance': {'before': 0, 'remaining': 0}, 'output_cleanup': {'before': 20, 'remaining': 0}}, 'backlog_remaining': 0}}, 'backlog': {'embeddings': {'before': 20, 'remaining': 0}, 'summaries': {'before': 20, 'remaining': 10}, 'ai_relevance': {'before': 69, 'remaining': 0}, 'importance': {'before': 0, 'remaining': 0}, 'output_cleanup': {'before': 20, 'remaining': 0}}, 'backlog_remaining': 10}

## LLM Calls
- Total: 150
- Enrichment: 11
- Publish: 139

## Enrichment Backlog
- Remaining: 10
- embeddings: 0
- summaries: 10
- ai_relevance: 0
- importance: 0
- output_cleanup: 0

## Stage Timings (seconds)
- load_sources_and_state: 0.04
- ingestion: 27.22
- normalize: 0.19
- dedupe: 0.13
- llm_enrich: 16.89
- cluster: 0.28
- score: 0.04
- write_intermediate_outputs: 0.55
- publish: 341.99
- persist_llm_cache: 0.26