# Pipeline Report

- Timestamp: 2026-11-30T15:02:59.450777Z
- Sources configured: 95
- Raw items: 7435
- Stories: 5812
- Clusters: 5780
- LLM: {'status': 'ok', 'calls': 469, 'ok': 469, 'errors': 0, 'skipped': 0, 'by_kind': {'ai_relevance': 197, 'importance': 196, 'output_cleanup': 50}, 'stages': {'enrichment': {'status': 'ok', 'calls': 26, 'ok': 26, 'errors': 0, 'skipped': 0, 'backlog': {'embeddings': {'before': 50, 'remaining': 0}, 'summaries': {'before': 48, 'remaining': 23}}}, 'publish': {'status': 'ok', 'calls': 443, 'ok': 443, 'errors': 0, 'skipped': 0, 'by_kind': {'ai_relevance': 197, 'importance': 196, 'output_cleanup': 50}, 'by_model': {'openai/gpt-4.1-mini': 443}, 'backlog': {'ai_relevance': {'before': 197, 'remaining': 0}, 'importance': {'before': 0, 'remaining': 0}, 'output_cleanup': {'before': 50, 'remaining': 0}}, 'backlog_remaining': 0}}, 'backlog': {'embeddings': {'before': 50, 'remaining': 0}, 'summaries': {'before': 48, 'remaining': 23}, 'ai_relevance': {'before': 197, 'remaining': 0}, 'importance': {'before': 0, 'remaining': 0}, 'output_cleanup': {'before': 50, 'remaining': 0}}, 'backlog_remaining': 23}

## LLM Calls
- Total: 469
- Enrichment: 26
- Publish: 443

## Enrichment Backlog
- Remaining: 23
- embeddings: 0
- summaries: 23
- ai_relevance: 0
- importance: 0
- output_cleanup: 0

## Stage Timings (seconds)
- load_sources_and_state: 0.02
- ingestion: 27.64
- normalize: 0.24
- dedupe: 0.14
- llm_enrich: 50.41
- cluster: 0.21
- score: 0.04
- write_intermediate_outputs: 0.75
- publish: 2568.79
- persist_llm_cache: 0.24