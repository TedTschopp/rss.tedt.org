# Pipeline Report

- Timestamp: 2026-12-25T05:09:06.824847Z
- Sources configured: 95
- Raw items: 4914
- Stories: 4733
- Clusters: 4702
- LLM: {'status': 'ok', 'calls': 162, 'ok': 162, 'errors': 0, 'skipped': 0, 'by_kind': {'ai_relevance': 70, 'importance': 61, 'output_cleanup': 20}, 'stages': {'enrichment': {'status': 'ok', 'calls': 11, 'ok': 11, 'errors': 0, 'skipped': 0, 'backlog': {'embeddings': {'before': 20, 'remaining': 0}, 'summaries': {'before': 20, 'remaining': 10}}}, 'publish': {'status': 'ok', 'calls': 151, 'ok': 151, 'errors': 0, 'skipped': 0, 'by_kind': {'ai_relevance': 70, 'importance': 61, 'output_cleanup': 20}, 'by_model': {'openai/gpt-6-luna': 151}, 'backlog': {'ai_relevance': {'before': 70, 'remaining': 0}, 'importance': {'before': 0, 'remaining': 0}, 'output_cleanup': {'before': 20, 'remaining': 0}}, 'backlog_remaining': 0}}, 'backlog': {'embeddings': {'before': 20, 'remaining': 0}, 'summaries': {'before': 20, 'remaining': 10}, 'ai_relevance': {'before': 70, 'remaining': 0}, 'importance': {'before': 0, 'remaining': 0}, 'output_cleanup': {'before': 20, 'remaining': 0}}, 'backlog_remaining': 10}

## LLM Calls
- Total: 162
- Enrichment: 11
- Publish: 151

## Enrichment Backlog
- Remaining: 10
- embeddings: 0
- summaries: 10
- ai_relevance: 0
- importance: 0
- output_cleanup: 0

## Stage Timings (seconds)
- load_sources_and_state: 0.04
- ingestion: 27.14
- normalize: 0.23
- dedupe: 0.15
- llm_enrich: 22.35
- cluster: 0.29
- score: 0.05
- write_intermediate_outputs: 0.64
- publish: 365.00
- persist_llm_cache: 0.29