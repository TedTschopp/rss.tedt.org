# Pipeline Report

- Timestamp: 2026-12-16T15:32:04.085793Z
- Sources configured: 95
- Raw items: 6849
- Stories: 5315
- Clusters: 5284
- LLM: {'status': 'ok', 'calls': 467, 'ok': 467, 'errors': 0, 'skipped': 0, 'by_kind': {'ai_relevance': 196, 'importance': 195, 'output_cleanup': 50}, 'stages': {'enrichment': {'status': 'ok', 'calls': 26, 'ok': 26, 'errors': 0, 'skipped': 0, 'backlog': {'embeddings': {'before': 50, 'remaining': 0}, 'summaries': {'before': 50, 'remaining': 25}}}, 'publish': {'status': 'ok', 'calls': 441, 'ok': 441, 'errors': 0, 'skipped': 0, 'by_kind': {'ai_relevance': 196, 'importance': 195, 'output_cleanup': 50}, 'by_model': {'openai/gpt-4.1-mini': 441}, 'backlog': {'ai_relevance': {'before': 196, 'remaining': 0}, 'importance': {'before': 0, 'remaining': 0}, 'output_cleanup': {'before': 50, 'remaining': 0}}, 'backlog_remaining': 0}}, 'backlog': {'embeddings': {'before': 50, 'remaining': 0}, 'summaries': {'before': 50, 'remaining': 25}, 'ai_relevance': {'before': 196, 'remaining': 0}, 'importance': {'before': 0, 'remaining': 0}, 'output_cleanup': {'before': 50, 'remaining': 0}}, 'backlog_remaining': 25}

## LLM Calls
- Total: 467
- Enrichment: 26
- Publish: 441

## Enrichment Backlog
- Remaining: 25
- embeddings: 0
- summaries: 25
- ai_relevance: 0
- importance: 0
- output_cleanup: 0

## Stage Timings (seconds)
- load_sources_and_state: 0.04
- ingestion: 27.62
- normalize: 0.35
- dedupe: 0.19
- llm_enrich: 46.06
- cluster: 0.30
- score: 0.04
- write_intermediate_outputs: 0.75
- publish: 2461.86
- persist_llm_cache: 0.26