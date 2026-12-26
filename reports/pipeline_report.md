# Pipeline Report

- Timestamp: 2026-12-26T20:07:00.699086Z
- Sources configured: 95
- Raw items: 3947
- Stories: 3911
- Clusters: 3879
- LLM: {'status': 'ok', 'calls': 95, 'ok': 95, 'errors': 0, 'skipped': 0, 'by_kind': {'ai_relevance': 38, 'importance': 26, 'output_cleanup': 20}, 'stages': {'enrichment': {'status': 'ok', 'calls': 11, 'ok': 11, 'errors': 0, 'skipped': 0, 'backlog': {'embeddings': {'before': 20, 'remaining': 0}, 'summaries': {'before': 20, 'remaining': 10}}}, 'publish': {'status': 'ok', 'calls': 84, 'ok': 84, 'errors': 0, 'skipped': 0, 'by_kind': {'ai_relevance': 38, 'importance': 26, 'output_cleanup': 20}, 'by_model': {'openai/gpt-6-luna': 84}, 'backlog': {'ai_relevance': {'before': 38, 'remaining': 0}, 'importance': {'before': 0, 'remaining': 0}, 'output_cleanup': {'before': 20, 'remaining': 0}}, 'backlog_remaining': 0}}, 'backlog': {'embeddings': {'before': 20, 'remaining': 0}, 'summaries': {'before': 20, 'remaining': 10}, 'ai_relevance': {'before': 38, 'remaining': 0}, 'importance': {'before': 0, 'remaining': 0}, 'output_cleanup': {'before': 20, 'remaining': 0}}, 'backlog_remaining': 10}

## LLM Calls
- Total: 95
- Enrichment: 11
- Publish: 84

## Enrichment Backlog
- Remaining: 10
- embeddings: 0
- summaries: 10
- ai_relevance: 0
- importance: 0
- output_cleanup: 0

## Stage Timings (seconds)
- load_sources_and_state: 0.04
- ingestion: 27.16
- normalize: 0.17
- dedupe: 0.11
- llm_enrich: 16.11
- cluster: 0.28
- score: 0.04
- write_intermediate_outputs: 0.51
- publish: 195.12
- persist_llm_cache: 0.28