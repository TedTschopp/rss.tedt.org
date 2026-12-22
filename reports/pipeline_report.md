# Pipeline Report

- Timestamp: 2026-12-22T11:04:49.626123Z
- Sources configured: 95
- Raw items: 8250
- Stories: 5937
- Clusters: 5905
- LLM: {'status': 'ok', 'calls': 462, 'ok': 462, 'errors': 0, 'skipped': 0, 'by_kind': {'ai_relevance': 194, 'importance': 192, 'output_cleanup': 50}, 'stages': {'enrichment': {'status': 'ok', 'calls': 26, 'ok': 26, 'errors': 0, 'skipped': 0, 'backlog': {'embeddings': {'before': 50, 'remaining': 0}, 'summaries': {'before': 50, 'remaining': 26}}}, 'publish': {'status': 'ok', 'calls': 436, 'ok': 436, 'errors': 0, 'skipped': 0, 'by_kind': {'ai_relevance': 194, 'importance': 192, 'output_cleanup': 50}, 'by_model': {'openai/gpt-6-luna': 436}, 'backlog': {'ai_relevance': {'before': 194, 'remaining': 0}, 'importance': {'before': 0, 'remaining': 0}, 'output_cleanup': {'before': 50, 'remaining': 0}}, 'backlog_remaining': 0}}, 'backlog': {'embeddings': {'before': 50, 'remaining': 0}, 'summaries': {'before': 50, 'remaining': 26}, 'ai_relevance': {'before': 194, 'remaining': 0}, 'importance': {'before': 0, 'remaining': 0}, 'output_cleanup': {'before': 50, 'remaining': 0}}, 'backlog_remaining': 26}

## LLM Calls
- Total: 462
- Enrichment: 26
- Publish: 436

## Enrichment Backlog
- Remaining: 26
- embeddings: 0
- summaries: 26
- ai_relevance: 0
- importance: 0
- output_cleanup: 0

## Stage Timings (seconds)
- load_sources_and_state: 0.02
- ingestion: 27.98
- normalize: 0.26
- dedupe: 0.14
- llm_enrich: 47.05
- cluster: 0.20
- score: 0.04
- write_intermediate_outputs: 0.78
- publish: 1165.63
- persist_llm_cache: 0.24