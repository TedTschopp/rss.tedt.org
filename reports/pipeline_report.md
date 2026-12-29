# Pipeline Report

- Timestamp: 2026-12-29T06:26:59.225194Z
- Sources configured: 95
- Raw items: 4254
- Stories: 4216
- Clusters: 4183
- LLM: {'status': 'ok', 'calls': 164, 'ok': 164, 'errors': 0, 'skipped': 0, 'by_kind': {'ai_relevance': 78, 'importance': 55, 'output_cleanup': 20}, 'stages': {'enrichment': {'status': 'ok', 'calls': 11, 'ok': 11, 'errors': 0, 'skipped': 0, 'backlog': {'embeddings': {'before': 20, 'remaining': 0}, 'summaries': {'before': 20, 'remaining': 10}}}, 'publish': {'status': 'ok', 'calls': 153, 'ok': 153, 'errors': 0, 'skipped': 0, 'by_kind': {'ai_relevance': 78, 'importance': 55, 'output_cleanup': 20}, 'by_model': {'openai/gpt-6-luna': 153}, 'backlog': {'ai_relevance': {'before': 78, 'remaining': 0}, 'importance': {'before': 0, 'remaining': 0}, 'output_cleanup': {'before': 20, 'remaining': 0}}, 'backlog_remaining': 0}}, 'backlog': {'embeddings': {'before': 20, 'remaining': 0}, 'summaries': {'before': 20, 'remaining': 10}, 'ai_relevance': {'before': 78, 'remaining': 0}, 'importance': {'before': 0, 'remaining': 0}, 'output_cleanup': {'before': 20, 'remaining': 0}}, 'backlog_remaining': 10}

## LLM Calls
- Total: 164
- Enrichment: 11
- Publish: 153

## Enrichment Backlog
- Remaining: 10
- embeddings: 0
- summaries: 10
- ai_relevance: 0
- importance: 0
- output_cleanup: 0

## Stage Timings (seconds)
- load_sources_and_state: 0.03
- ingestion: 27.17
- normalize: 0.13
- dedupe: 0.10
- llm_enrich: 21.30
- cluster: 0.23
- score: 0.03
- write_intermediate_outputs: 0.54
- publish: 346.73
- persist_llm_cache: 0.27