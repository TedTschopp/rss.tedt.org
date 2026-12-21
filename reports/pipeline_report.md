# Pipeline Report

- Timestamp: 2026-12-21T11:26:01.424649Z
- Sources configured: 95
- Raw items: 6273
- Stories: 4854
- Clusters: 4823
- LLM: {'status': 'ok', 'calls': 468, 'ok': 468, 'errors': 0, 'skipped': 0, 'by_kind': {'ai_relevance': 198, 'importance': 194, 'output_cleanup': 50}, 'stages': {'enrichment': {'status': 'ok', 'calls': 26, 'ok': 26, 'errors': 0, 'skipped': 0, 'backlog': {'embeddings': {'before': 50, 'remaining': 0}, 'summaries': {'before': 50, 'remaining': 25}}}, 'publish': {'status': 'ok', 'calls': 442, 'ok': 442, 'errors': 0, 'skipped': 0, 'by_kind': {'ai_relevance': 198, 'importance': 194, 'output_cleanup': 50}, 'by_model': {'openai/gpt-6-luna': 442}, 'backlog': {'ai_relevance': {'before': 198, 'remaining': 0}, 'importance': {'before': 0, 'remaining': 0}, 'output_cleanup': {'before': 50, 'remaining': 0}}, 'backlog_remaining': 0}}, 'backlog': {'embeddings': {'before': 50, 'remaining': 0}, 'summaries': {'before': 50, 'remaining': 25}, 'ai_relevance': {'before': 198, 'remaining': 0}, 'importance': {'before': 0, 'remaining': 0}, 'output_cleanup': {'before': 50, 'remaining': 0}}, 'backlog_remaining': 25}

## LLM Calls
- Total: 468
- Enrichment: 26
- Publish: 442

## Enrichment Backlog
- Remaining: 25
- embeddings: 0
- summaries: 25
- ai_relevance: 0
- importance: 0
- output_cleanup: 0

## Stage Timings (seconds)
- load_sources_and_state: 0.04
- ingestion: 27.00
- normalize: 0.35
- dedupe: 0.18
- llm_enrich: 39.41
- cluster: 0.31
- score: 0.04
- write_intermediate_outputs: 0.77
- publish: 1068.50
- persist_llm_cache: 0.31