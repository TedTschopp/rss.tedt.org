# Pipeline Report

- Timestamp: 2026-12-24T21:13:10.183181Z
- Sources configured: 95
- Raw items: 5796
- Stories: 5082
- Clusters: 5051
- LLM: {'status': 'ok', 'calls': 82, 'ok': 82, 'errors': 0, 'skipped': 0, 'by_kind': {'ai_relevance': 31, 'importance': 20, 'output_cleanup': 20}, 'stages': {'enrichment': {'status': 'ok', 'calls': 11, 'ok': 11, 'errors': 0, 'skipped': 0, 'backlog': {'embeddings': {'before': 20, 'remaining': 0}, 'summaries': {'before': 20, 'remaining': 10}}}, 'publish': {'status': 'ok', 'calls': 71, 'ok': 71, 'errors': 0, 'skipped': 0, 'by_kind': {'ai_relevance': 31, 'importance': 20, 'output_cleanup': 20}, 'by_model': {'openai/gpt-6-luna': 71}, 'backlog': {'ai_relevance': {'before': 31, 'remaining': 0}, 'importance': {'before': 0, 'remaining': 0}, 'output_cleanup': {'before': 20, 'remaining': 0}}, 'backlog_remaining': 0}}, 'backlog': {'embeddings': {'before': 20, 'remaining': 0}, 'summaries': {'before': 20, 'remaining': 10}, 'ai_relevance': {'before': 31, 'remaining': 0}, 'importance': {'before': 0, 'remaining': 0}, 'output_cleanup': {'before': 20, 'remaining': 0}}, 'backlog_remaining': 10}

## LLM Calls
- Total: 82
- Enrichment: 11
- Publish: 71

## Enrichment Backlog
- Remaining: 10
- embeddings: 0
- summaries: 10
- ai_relevance: 0
- importance: 0
- output_cleanup: 0

## Stage Timings (seconds)
- load_sources_and_state: 0.03
- ingestion: 26.63
- normalize: 0.18
- dedupe: 0.11
- llm_enrich: 15.10
- cluster: 0.22
- score: 0.03
- write_intermediate_outputs: 0.51
- publish: 146.35
- persist_llm_cache: 0.20