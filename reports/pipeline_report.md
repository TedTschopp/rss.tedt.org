# Pipeline Report

- Timestamp: 2026-12-30T22:03:11.118985Z
- Sources configured: 95
- Raw items: 4705
- Stories: 4649
- Clusters: 4613
- LLM: {'status': 'ok', 'calls': 160, 'ok': 160, 'errors': 0, 'skipped': 0, 'by_kind': {'ai_relevance': 72, 'importance': 57, 'output_cleanup': 20}, 'stages': {'enrichment': {'status': 'ok', 'calls': 11, 'ok': 11, 'errors': 0, 'skipped': 0, 'backlog': {'embeddings': {'before': 19, 'remaining': 0}, 'summaries': {'before': 20, 'remaining': 10}}}, 'publish': {'status': 'ok', 'calls': 149, 'ok': 149, 'errors': 0, 'skipped': 0, 'by_kind': {'ai_relevance': 72, 'importance': 57, 'output_cleanup': 20}, 'by_model': {'openai/gpt-6-luna': 149}, 'backlog': {'ai_relevance': {'before': 72, 'remaining': 0}, 'importance': {'before': 0, 'remaining': 0}, 'output_cleanup': {'before': 20, 'remaining': 0}}, 'backlog_remaining': 0}}, 'backlog': {'embeddings': {'before': 19, 'remaining': 0}, 'summaries': {'before': 20, 'remaining': 10}, 'ai_relevance': {'before': 72, 'remaining': 0}, 'importance': {'before': 0, 'remaining': 0}, 'output_cleanup': {'before': 20, 'remaining': 0}}, 'backlog_remaining': 10}

## LLM Calls
- Total: 160
- Enrichment: 11
- Publish: 149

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
- normalize: 0.13
- dedupe: 0.09
- llm_enrich: 14.72
- cluster: 0.22
- score: 0.03
- write_intermediate_outputs: 0.43
- publish: 347.88
- persist_llm_cache: 0.20