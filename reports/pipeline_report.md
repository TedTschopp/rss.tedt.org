# Pipeline Report

- Timestamp: 2026-12-22T21:28:51.216977Z
- Sources configured: 95
- Raw items: 4533
- Stories: 4496
- Clusters: 4465
- LLM: {'status': 'ok', 'calls': 162, 'ok': 162, 'errors': 0, 'skipped': 0, 'by_kind': {'ai_relevance': 74, 'importance': 58, 'output_cleanup': 19}, 'stages': {'enrichment': {'status': 'ok', 'calls': 11, 'ok': 11, 'errors': 0, 'skipped': 0, 'backlog': {'embeddings': {'before': 19, 'remaining': 0}, 'summaries': {'before': 20, 'remaining': 10}}}, 'publish': {'status': 'ok', 'calls': 151, 'ok': 151, 'errors': 0, 'skipped': 0, 'by_kind': {'ai_relevance': 74, 'importance': 58, 'output_cleanup': 19}, 'by_model': {'openai/gpt-6-luna': 151}, 'backlog': {'ai_relevance': {'before': 74, 'remaining': 0}, 'importance': {'before': 0, 'remaining': 0}, 'output_cleanup': {'before': 19, 'remaining': 0}}, 'backlog_remaining': 0}}, 'backlog': {'embeddings': {'before': 19, 'remaining': 0}, 'summaries': {'before': 20, 'remaining': 10}, 'ai_relevance': {'before': 74, 'remaining': 0}, 'importance': {'before': 0, 'remaining': 0}, 'output_cleanup': {'before': 19, 'remaining': 0}}, 'backlog_remaining': 10}

## LLM Calls
- Total: 162
- Enrichment: 11
- Publish: 151

## Enrichment Backlog
- Remaining: 10
- embeddings: 0
- summaries: 10
- ai_relevance: 0
- importance: 0
- output_cleanup: 0

## Stage Timings (seconds)
- load_sources_and_state: 0.02
- ingestion: 27.48
- normalize: 0.11
- dedupe: 0.09
- llm_enrich: 18.82
- cluster: 0.19
- score: 0.03
- write_intermediate_outputs: 0.50
- publish: 448.54
- persist_llm_cache: 0.22