# Pipeline Report

- Timestamp: 2026-12-30T11:26:20.140953Z
- Sources configured: 95
- Raw items: 4169
- Stories: 4134
- Clusters: 4099
- LLM: {'status': 'ok', 'calls': 401, 'ok': 401, 'errors': 0, 'skipped': 0, 'by_kind': {'ai_relevance': 184, 'importance': 141, 'output_cleanup': 50}, 'stages': {'enrichment': {'status': 'ok', 'calls': 26, 'ok': 26, 'errors': 0, 'skipped': 0, 'backlog': {'embeddings': {'before': 50, 'remaining': 0}, 'summaries': {'before': 50, 'remaining': 25}}}, 'publish': {'status': 'ok', 'calls': 375, 'ok': 375, 'errors': 0, 'skipped': 0, 'by_kind': {'ai_relevance': 184, 'importance': 141, 'output_cleanup': 50}, 'by_model': {'openai/gpt-6-luna': 375}, 'backlog': {'ai_relevance': {'before': 184, 'remaining': 0}, 'importance': {'before': 0, 'remaining': 0}, 'output_cleanup': {'before': 50, 'remaining': 0}}, 'backlog_remaining': 0}}, 'backlog': {'embeddings': {'before': 50, 'remaining': 0}, 'summaries': {'before': 50, 'remaining': 25}, 'ai_relevance': {'before': 184, 'remaining': 0}, 'importance': {'before': 0, 'remaining': 0}, 'output_cleanup': {'before': 50, 'remaining': 0}}, 'backlog_remaining': 25}

## LLM Calls
- Total: 401
- Enrichment: 26
- Publish: 375

## Enrichment Backlog
- Remaining: 25
- embeddings: 0
- summaries: 25
- ai_relevance: 0
- importance: 0
- output_cleanup: 0

## Stage Timings (seconds)
- load_sources_and_state: 0.05
- ingestion: 27.32
- normalize: 0.18
- dedupe: 0.12
- llm_enrich: 34.25
- cluster: 0.29
- score: 0.03
- write_intermediate_outputs: 0.55
- publish: 880.98
- persist_llm_cache: 0.30