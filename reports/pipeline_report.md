# Pipeline Report

- Timestamp: 2026-12-06T12:45:10.198540Z
- Sources configured: 95
- Raw items: 3938
- Stories: 3904
- Clusters: 3873
- LLM: {'status': 'degraded', 'calls': 215, 'ok': 214, 'errors': 1, 'skipped': 0, 'by_kind': {'ai_relevance': 84, 'importance': 56, 'output_cleanup': 49}, 'stages': {'enrichment': {'status': 'ok', 'calls': 26, 'ok': 26, 'errors': 0, 'skipped': 0, 'backlog': {'embeddings': {'before': 50, 'remaining': 0}, 'summaries': {'before': 50, 'remaining': 25}}}, 'publish': {'status': 'degraded', 'calls': 189, 'ok': 188, 'errors': 1, 'skipped': 0, 'by_kind': {'ai_relevance': 84, 'importance': 56, 'output_cleanup': 49}, 'by_model': {'openai/gpt-4.1-mini': 189}, 'backlog': {'ai_relevance': {'before': 84, 'remaining': 0}, 'importance': {'before': 1, 'remaining': 1}, 'output_cleanup': {'before': 49, 'remaining': 0}}, 'backlog_remaining': 1}}, 'backlog': {'embeddings': {'before': 50, 'remaining': 0}, 'summaries': {'before': 50, 'remaining': 25}, 'ai_relevance': {'before': 84, 'remaining': 0}, 'importance': {'before': 1, 'remaining': 1}, 'output_cleanup': {'before': 49, 'remaining': 0}}, 'backlog_remaining': 26}

## LLM Calls
- Total: 215
- Enrichment: 26
- Publish: 189

## Enrichment Backlog
- Remaining: 26
- embeddings: 0
- summaries: 25
- ai_relevance: 0
- importance: 1
- output_cleanup: 0

## Stage Timings (seconds)
- load_sources_and_state: 0.02
- ingestion: 27.64
- normalize: 0.10
- dedupe: 0.07
- llm_enrich: 36.08
- cluster: 0.19
- score: 0.03
- write_intermediate_outputs: 0.42
- publish: 863.98
- persist_llm_cache: 0.25