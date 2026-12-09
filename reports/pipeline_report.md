# Pipeline Report

- Timestamp: 2026-12-09T23:31:16.773814Z
- Sources configured: 95
- Raw items: 4797
- Stories: 4756
- Clusters: 4724
- LLM: {'status': 'degraded', 'calls': 164, 'ok': 162, 'errors': 2, 'skipped': 0, 'by_kind': {'ai_relevance': 76, 'importance': 58, 'output_cleanup': 19}, 'stages': {'enrichment': {'status': 'ok', 'calls': 11, 'ok': 11, 'errors': 0, 'skipped': 0, 'backlog': {'embeddings': {'before': 20, 'remaining': 0}, 'summaries': {'before': 20, 'remaining': 10}}}, 'publish': {'status': 'degraded', 'calls': 153, 'ok': 151, 'errors': 2, 'skipped': 0, 'by_kind': {'ai_relevance': 76, 'importance': 58, 'output_cleanup': 19}, 'by_model': {'openai/gpt-4.1-mini': 153}, 'backlog': {'ai_relevance': {'before': 76, 'remaining': 0}, 'importance': {'before': 0, 'remaining': 2}, 'output_cleanup': {'before': 19, 'remaining': 0}}, 'backlog_remaining': 2}}, 'backlog': {'embeddings': {'before': 20, 'remaining': 0}, 'summaries': {'before': 20, 'remaining': 10}, 'ai_relevance': {'before': 76, 'remaining': 0}, 'importance': {'before': 0, 'remaining': 2}, 'output_cleanup': {'before': 19, 'remaining': 0}}, 'backlog_remaining': 12}

## LLM Calls
- Total: 164
- Enrichment: 11
- Publish: 153

## Enrichment Backlog
- Remaining: 12
- embeddings: 0
- summaries: 10
- ai_relevance: 0
- importance: 2
- output_cleanup: 0

## Stage Timings (seconds)
- load_sources_and_state: 0.02
- ingestion: 26.97
- normalize: 0.14
- dedupe: 0.09
- llm_enrich: 21.44
- cluster: 0.19
- score: 0.03
- write_intermediate_outputs: 0.49
- publish: 856.21
- persist_llm_cache: 0.21