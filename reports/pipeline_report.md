# Pipeline Report

- Timestamp: 2026-12-28T18:53:44.602707Z
- Sources configured: 95
- Raw items: 4364
- Stories: 4307
- Clusters: 4272
- LLM: {'status': 'ok', 'calls': 164, 'ok': 164, 'errors': 0, 'skipped': 0, 'by_kind': {'ai_relevance': 77, 'importance': 56, 'output_cleanup': 20}, 'stages': {'enrichment': {'status': 'ok', 'calls': 11, 'ok': 11, 'errors': 0, 'skipped': 0, 'backlog': {'embeddings': {'before': 20, 'remaining': 0}, 'summaries': {'before': 19, 'remaining': 9}}}, 'publish': {'status': 'ok', 'calls': 153, 'ok': 153, 'errors': 0, 'skipped': 0, 'by_kind': {'ai_relevance': 77, 'importance': 56, 'output_cleanup': 20}, 'by_model': {'openai/gpt-6-luna': 153}, 'backlog': {'ai_relevance': {'before': 77, 'remaining': 0}, 'importance': {'before': 0, 'remaining': 0}, 'output_cleanup': {'before': 20, 'remaining': 0}}, 'backlog_remaining': 0}}, 'backlog': {'embeddings': {'before': 20, 'remaining': 0}, 'summaries': {'before': 19, 'remaining': 9}, 'ai_relevance': {'before': 77, 'remaining': 0}, 'importance': {'before': 0, 'remaining': 0}, 'output_cleanup': {'before': 20, 'remaining': 0}}, 'backlog_remaining': 9}

## LLM Calls
- Total: 164
- Enrichment: 11
- Publish: 153

## Enrichment Backlog
- Remaining: 9
- embeddings: 0
- summaries: 9
- ai_relevance: 0
- importance: 0
- output_cleanup: 0

## Stage Timings (seconds)
- load_sources_and_state: 0.03
- ingestion: 27.33
- normalize: 0.12
- dedupe: 0.09
- llm_enrich: 17.40
- cluster: 0.20
- score: 0.03
- write_intermediate_outputs: 0.41
- publish: 384.87
- persist_llm_cache: 0.19