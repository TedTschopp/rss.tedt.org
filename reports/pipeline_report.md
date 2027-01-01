# Pipeline Report

- Timestamp: 2027-01-01T16:36:33.487932Z
- Sources configured: 95
- Raw items: 3643
- Stories: 3609
- Clusters: 3577
- LLM: {'status': 'ok', 'calls': 127, 'ok': 127, 'errors': 0, 'skipped': 0, 'by_kind': {'ai_relevance': 56, 'importance': 40, 'output_cleanup': 20}, 'stages': {'enrichment': {'status': 'ok', 'calls': 11, 'ok': 11, 'errors': 0, 'skipped': 0, 'backlog': {'embeddings': {'before': 20, 'remaining': 0}, 'summaries': {'before': 20, 'remaining': 10}}}, 'publish': {'status': 'ok', 'calls': 116, 'ok': 116, 'errors': 0, 'skipped': 0, 'by_kind': {'ai_relevance': 56, 'importance': 40, 'output_cleanup': 20}, 'by_model': {'openai/gpt-6-luna': 116}, 'backlog': {'ai_relevance': {'before': 56, 'remaining': 0}, 'importance': {'before': 0, 'remaining': 0}, 'output_cleanup': {'before': 20, 'remaining': 0}}, 'backlog_remaining': 0}}, 'backlog': {'embeddings': {'before': 20, 'remaining': 0}, 'summaries': {'before': 20, 'remaining': 10}, 'ai_relevance': {'before': 56, 'remaining': 0}, 'importance': {'before': 0, 'remaining': 0}, 'output_cleanup': {'before': 20, 'remaining': 0}}, 'backlog_remaining': 10}

## LLM Calls
- Total: 127
- Enrichment: 11
- Publish: 116

## Enrichment Backlog
- Remaining: 10
- embeddings: 0
- summaries: 10
- ai_relevance: 0
- importance: 0
- output_cleanup: 0

## Stage Timings (seconds)
- load_sources_and_state: 0.02
- ingestion: 27.28
- normalize: 0.09
- dedupe: 0.07
- llm_enrich: 16.24
- cluster: 0.17
- score: 0.03
- write_intermediate_outputs: 0.40
- publish: 268.13
- persist_llm_cache: 0.24