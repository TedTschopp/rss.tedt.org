# Pipeline Report

- Timestamp: 2027-01-02T10:57:07.446150Z
- Sources configured: 95
- Raw items: 3713
- Stories: 3659
- Clusters: 3624
- LLM: {'status': 'ok', 'calls': 252, 'ok': 252, 'errors': 0, 'skipped': 0, 'by_kind': {'ai_relevance': 102, 'importance': 74, 'output_cleanup': 50}, 'stages': {'enrichment': {'status': 'ok', 'calls': 26, 'ok': 26, 'errors': 0, 'skipped': 0, 'backlog': {'embeddings': {'before': 49, 'remaining': 0}, 'summaries': {'before': 50, 'remaining': 25}}}, 'publish': {'status': 'ok', 'calls': 226, 'ok': 226, 'errors': 0, 'skipped': 0, 'by_kind': {'ai_relevance': 102, 'importance': 74, 'output_cleanup': 50}, 'by_model': {'openai/gpt-6-luna': 226}, 'backlog': {'ai_relevance': {'before': 102, 'remaining': 0}, 'importance': {'before': 0, 'remaining': 0}, 'output_cleanup': {'before': 50, 'remaining': 0}}, 'backlog_remaining': 0}}, 'backlog': {'embeddings': {'before': 49, 'remaining': 0}, 'summaries': {'before': 50, 'remaining': 25}, 'ai_relevance': {'before': 102, 'remaining': 0}, 'importance': {'before': 0, 'remaining': 0}, 'output_cleanup': {'before': 50, 'remaining': 0}}, 'backlog_remaining': 25}

## LLM Calls
- Total: 252
- Enrichment: 26
- Publish: 226

## Enrichment Backlog
- Remaining: 25
- embeddings: 0
- summaries: 25
- ai_relevance: 0
- importance: 0
- output_cleanup: 0

## Stage Timings (seconds)
- load_sources_and_state: 0.03
- ingestion: 26.59
- normalize: 0.10
- dedupe: 0.07
- llm_enrich: 35.21
- cluster: 0.19
- score: 0.02
- write_intermediate_outputs: 0.34
- publish: 511.13
- persist_llm_cache: 0.19