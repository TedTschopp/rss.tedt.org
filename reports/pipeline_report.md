# Pipeline Report

- Timestamp: 2026-12-25T11:22:10.574905Z
- Sources configured: 95
- Raw items: 5960
- Stories: 4951
- Clusters: 4920
- LLM: {'status': 'ok', 'calls': 467, 'ok': 467, 'errors': 0, 'skipped': 0, 'by_kind': {'ai_relevance': 199, 'importance': 192, 'output_cleanup': 50}, 'stages': {'enrichment': {'status': 'ok', 'calls': 26, 'ok': 26, 'errors': 0, 'skipped': 0, 'backlog': {'embeddings': {'before': 50, 'remaining': 0}, 'summaries': {'before': 49, 'remaining': 24}}}, 'publish': {'status': 'ok', 'calls': 441, 'ok': 441, 'errors': 0, 'skipped': 0, 'by_kind': {'ai_relevance': 199, 'importance': 192, 'output_cleanup': 50}, 'by_model': {'openai/gpt-6-luna': 441}, 'backlog': {'ai_relevance': {'before': 199, 'remaining': 0}, 'importance': {'before': 0, 'remaining': 0}, 'output_cleanup': {'before': 50, 'remaining': 0}}, 'backlog_remaining': 0}}, 'backlog': {'embeddings': {'before': 50, 'remaining': 0}, 'summaries': {'before': 49, 'remaining': 24}, 'ai_relevance': {'before': 199, 'remaining': 0}, 'importance': {'before': 0, 'remaining': 0}, 'output_cleanup': {'before': 50, 'remaining': 0}}, 'backlog_remaining': 24}

## LLM Calls
- Total: 467
- Enrichment: 26
- Publish: 441

## Enrichment Backlog
- Remaining: 24
- embeddings: 0
- summaries: 24
- ai_relevance: 0
- importance: 0
- output_cleanup: 0

## Stage Timings (seconds)
- load_sources_and_state: 0.02
- ingestion: 27.43
- normalize: 0.19
- dedupe: 0.11
- llm_enrich: 38.32
- cluster: 0.23
- score: 0.03
- write_intermediate_outputs: 0.61
- publish: 1123.97
- persist_llm_cache: 0.23