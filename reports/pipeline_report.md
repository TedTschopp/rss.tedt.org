# Pipeline Report

- Timestamp: 2026-12-22T06:05:10.073336Z
- Sources configured: 95
- Raw items: 4488
- Stories: 4450
- Clusters: 4418
- LLM: {'status': 'ok', 'calls': 165, 'ok': 165, 'errors': 0, 'skipped': 0, 'by_kind': {'ai_relevance': 76, 'importance': 58, 'output_cleanup': 20}, 'stages': {'enrichment': {'status': 'ok', 'calls': 11, 'ok': 11, 'errors': 0, 'skipped': 0, 'backlog': {'embeddings': {'before': 20, 'remaining': 0}, 'summaries': {'before': 20, 'remaining': 11}}}, 'publish': {'status': 'ok', 'calls': 154, 'ok': 154, 'errors': 0, 'skipped': 0, 'by_kind': {'ai_relevance': 76, 'importance': 58, 'output_cleanup': 20}, 'by_model': {'openai/gpt-6-luna': 154}, 'backlog': {'ai_relevance': {'before': 76, 'remaining': 0}, 'importance': {'before': 0, 'remaining': 0}, 'output_cleanup': {'before': 20, 'remaining': 0}}, 'backlog_remaining': 0}}, 'backlog': {'embeddings': {'before': 20, 'remaining': 0}, 'summaries': {'before': 20, 'remaining': 11}, 'ai_relevance': {'before': 76, 'remaining': 0}, 'importance': {'before': 0, 'remaining': 0}, 'output_cleanup': {'before': 20, 'remaining': 0}}, 'backlog_remaining': 11}

## LLM Calls
- Total: 165
- Enrichment: 11
- Publish: 154

## Enrichment Backlog
- Remaining: 11
- embeddings: 0
- summaries: 11
- ai_relevance: 0
- importance: 0
- output_cleanup: 0

## Stage Timings (seconds)
- load_sources_and_state: 0.03
- ingestion: 27.82
- normalize: 0.14
- dedupe: 0.10
- llm_enrich: 18.12
- cluster: 0.23
- score: 0.04
- write_intermediate_outputs: 0.56
- publish: 401.02
- persist_llm_cache: 0.30