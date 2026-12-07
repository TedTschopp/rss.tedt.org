# Pipeline Report

- Timestamp: 2026-12-07T07:06:01.671899Z
- Sources configured: 95
- Raw items: 5870
- Stories: 4964
- Clusters: 4929
- LLM: {'status': 'ok', 'calls': 185, 'ok': 185, 'errors': 0, 'skipped': 0, 'by_kind': {'ai_relevance': 78, 'importance': 76, 'output_cleanup': 20}, 'stages': {'enrichment': {'status': 'ok', 'calls': 11, 'ok': 11, 'errors': 0, 'skipped': 0, 'backlog': {'embeddings': {'before': 19, 'remaining': 0}, 'summaries': {'before': 19, 'remaining': 9}}}, 'publish': {'status': 'ok', 'calls': 174, 'ok': 174, 'errors': 0, 'skipped': 0, 'by_kind': {'ai_relevance': 78, 'importance': 76, 'output_cleanup': 20}, 'by_model': {'openai/gpt-4.1-mini': 174}, 'backlog': {'ai_relevance': {'before': 78, 'remaining': 0}, 'importance': {'before': 0, 'remaining': 0}, 'output_cleanup': {'before': 20, 'remaining': 0}}, 'backlog_remaining': 0}}, 'backlog': {'embeddings': {'before': 19, 'remaining': 0}, 'summaries': {'before': 19, 'remaining': 9}, 'ai_relevance': {'before': 78, 'remaining': 0}, 'importance': {'before': 0, 'remaining': 0}, 'output_cleanup': {'before': 20, 'remaining': 0}}, 'backlog_remaining': 9}

## LLM Calls
- Total: 185
- Enrichment: 11
- Publish: 174

## Enrichment Backlog
- Remaining: 9
- embeddings: 0
- summaries: 9
- ai_relevance: 0
- importance: 0
- output_cleanup: 0

## Stage Timings (seconds)
- load_sources_and_state: 0.03
- ingestion: 27.55
- normalize: 0.20
- dedupe: 0.11
- llm_enrich: 20.82
- cluster: 0.22
- score: 0.03
- write_intermediate_outputs: 0.51
- publish: 835.17
- persist_llm_cache: 0.19