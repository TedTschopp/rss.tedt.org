# Pipeline Report

- Timestamp: 2026-12-29T16:28:05.120152Z
- Sources configured: 95
- Raw items: 4349
- Stories: 4309
- Clusters: 4275
- LLM: {'status': 'ok', 'calls': 159, 'ok': 159, 'errors': 0, 'skipped': 0, 'by_kind': {'ai_relevance': 76, 'importance': 52, 'output_cleanup': 20}, 'stages': {'enrichment': {'status': 'ok', 'calls': 11, 'ok': 11, 'errors': 0, 'skipped': 0, 'backlog': {'embeddings': {'before': 20, 'remaining': 0}, 'summaries': {'before': 20, 'remaining': 10}}}, 'publish': {'status': 'ok', 'calls': 148, 'ok': 148, 'errors': 0, 'skipped': 0, 'by_kind': {'ai_relevance': 76, 'importance': 52, 'output_cleanup': 20}, 'by_model': {'openai/gpt-6-luna': 148}, 'backlog': {'ai_relevance': {'before': 76, 'remaining': 0}, 'importance': {'before': 0, 'remaining': 0}, 'output_cleanup': {'before': 20, 'remaining': 0}}, 'backlog_remaining': 0}}, 'backlog': {'embeddings': {'before': 20, 'remaining': 0}, 'summaries': {'before': 20, 'remaining': 10}, 'ai_relevance': {'before': 76, 'remaining': 0}, 'importance': {'before': 0, 'remaining': 0}, 'output_cleanup': {'before': 20, 'remaining': 0}}, 'backlog_remaining': 10}

## LLM Calls
- Total: 159
- Enrichment: 11
- Publish: 148

## Enrichment Backlog
- Remaining: 10
- embeddings: 0
- summaries: 10
- ai_relevance: 0
- importance: 0
- output_cleanup: 0

## Stage Timings (seconds)
- load_sources_and_state: 0.02
- ingestion: 27.45
- normalize: 0.11
- dedupe: 0.08
- llm_enrich: 18.92
- cluster: 0.20
- score: 0.03
- write_intermediate_outputs: 0.48
- publish: 337.84
- persist_llm_cache: 0.25