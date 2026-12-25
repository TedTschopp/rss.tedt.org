# Pipeline Report

- Timestamp: 2026-12-25T21:18:48.703509Z
- Sources configured: 95
- Raw items: 3840
- Stories: 3806
- Clusters: 3775
- LLM: {'status': 'ok', 'calls': 107, 'ok': 107, 'errors': 0, 'skipped': 0, 'by_kind': {'ai_relevance': 46, 'importance': 30, 'output_cleanup': 20}, 'stages': {'enrichment': {'status': 'ok', 'calls': 11, 'ok': 11, 'errors': 0, 'skipped': 0, 'backlog': {'embeddings': {'before': 19, 'remaining': 0}, 'summaries': {'before': 19, 'remaining': 9}}}, 'publish': {'status': 'ok', 'calls': 96, 'ok': 96, 'errors': 0, 'skipped': 0, 'by_kind': {'ai_relevance': 46, 'importance': 30, 'output_cleanup': 20}, 'by_model': {'openai/gpt-6-luna': 96}, 'backlog': {'ai_relevance': {'before': 46, 'remaining': 0}, 'importance': {'before': 0, 'remaining': 0}, 'output_cleanup': {'before': 20, 'remaining': 0}}, 'backlog_remaining': 0}}, 'backlog': {'embeddings': {'before': 19, 'remaining': 0}, 'summaries': {'before': 19, 'remaining': 9}, 'ai_relevance': {'before': 46, 'remaining': 0}, 'importance': {'before': 0, 'remaining': 0}, 'output_cleanup': {'before': 20, 'remaining': 0}}, 'backlog_remaining': 9}

## LLM Calls
- Total: 107
- Enrichment: 11
- Publish: 96

## Enrichment Backlog
- Remaining: 9
- embeddings: 0
- summaries: 9
- ai_relevance: 0
- importance: 0
- output_cleanup: 0

## Stage Timings (seconds)
- load_sources_and_state: 0.04
- ingestion: 27.61
- normalize: 0.16
- dedupe: 0.11
- llm_enrich: 16.15
- cluster: 0.28
- score: 0.04
- write_intermediate_outputs: 0.51
- publish: 214.89
- persist_llm_cache: 0.27