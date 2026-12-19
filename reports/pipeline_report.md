# Pipeline Report

- Timestamp: 2026-12-19T04:27:29.117875Z
- Sources configured: 95
- Raw items: 4564
- Stories: 4517
- Clusters: 4486
- LLM: {'status': 'ok', 'calls': 155, 'ok': 155, 'errors': 0, 'skipped': 0, 'by_kind': {'ai_relevance': 72, 'importance': 52, 'output_cleanup': 20}, 'stages': {'enrichment': {'status': 'ok', 'calls': 11, 'ok': 11, 'errors': 0, 'skipped': 0, 'backlog': {'embeddings': {'before': 20, 'remaining': 0}, 'summaries': {'before': 20, 'remaining': 10}}}, 'publish': {'status': 'ok', 'calls': 144, 'ok': 144, 'errors': 0, 'skipped': 0, 'by_kind': {'ai_relevance': 72, 'importance': 52, 'output_cleanup': 20}, 'by_model': {'openai/gpt-4.1-mini': 144}, 'backlog': {'ai_relevance': {'before': 72, 'remaining': 0}, 'importance': {'before': 0, 'remaining': 0}, 'output_cleanup': {'before': 20, 'remaining': 0}}, 'backlog_remaining': 0}}, 'backlog': {'embeddings': {'before': 20, 'remaining': 0}, 'summaries': {'before': 20, 'remaining': 10}, 'ai_relevance': {'before': 72, 'remaining': 0}, 'importance': {'before': 0, 'remaining': 0}, 'output_cleanup': {'before': 20, 'remaining': 0}}, 'backlog_remaining': 10}

## LLM Calls
- Total: 155
- Enrichment: 11
- Publish: 144

## Enrichment Backlog
- Remaining: 10
- embeddings: 0
- summaries: 10
- ai_relevance: 0
- importance: 0
- output_cleanup: 0

## Stage Timings (seconds)
- load_sources_and_state: 0.04
- ingestion: 27.04
- normalize: 0.20
- dedupe: 0.13
- llm_enrich: 19.47
- cluster: 0.28
- score: 0.05
- write_intermediate_outputs: 0.60
- publish: 425.75
- persist_llm_cache: 0.28