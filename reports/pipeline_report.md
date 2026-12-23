# Pipeline Report

- Timestamp: 2026-12-23T11:03:50.910454Z
- Sources configured: 95
- Raw items: 6239
- Stories: 5060
- Clusters: 5029
- LLM: {'status': 'ok', 'calls': 460, 'ok': 460, 'errors': 0, 'skipped': 0, 'by_kind': {'ai_relevance': 195, 'importance': 189, 'output_cleanup': 50}, 'stages': {'enrichment': {'status': 'ok', 'calls': 26, 'ok': 26, 'errors': 0, 'skipped': 0, 'backlog': {'embeddings': {'before': 50, 'remaining': 0}, 'summaries': {'before': 50, 'remaining': 25}}}, 'publish': {'status': 'ok', 'calls': 434, 'ok': 434, 'errors': 0, 'skipped': 0, 'by_kind': {'ai_relevance': 195, 'importance': 189, 'output_cleanup': 50}, 'by_model': {'openai/gpt-6-luna': 434}, 'backlog': {'ai_relevance': {'before': 195, 'remaining': 0}, 'importance': {'before': 0, 'remaining': 0}, 'output_cleanup': {'before': 50, 'remaining': 0}}, 'backlog_remaining': 0}}, 'backlog': {'embeddings': {'before': 50, 'remaining': 0}, 'summaries': {'before': 50, 'remaining': 25}, 'ai_relevance': {'before': 195, 'remaining': 0}, 'importance': {'before': 0, 'remaining': 0}, 'output_cleanup': {'before': 50, 'remaining': 0}}, 'backlog_remaining': 25}

## LLM Calls
- Total: 460
- Enrichment: 26
- Publish: 434

## Enrichment Backlog
- Remaining: 25
- embeddings: 0
- summaries: 25
- ai_relevance: 0
- importance: 0
- output_cleanup: 0

## Stage Timings (seconds)
- load_sources_and_state: 0.03
- ingestion: 27.39
- normalize: 0.23
- dedupe: 0.14
- llm_enrich: 45.69
- cluster: 0.24
- score: 0.04
- write_intermediate_outputs: 0.77
- publish: 1023.17
- persist_llm_cache: 0.29