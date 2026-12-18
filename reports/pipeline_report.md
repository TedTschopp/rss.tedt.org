# Pipeline Report

- Timestamp: 2026-12-18T20:40:39.410589Z
- Sources configured: 95
- Raw items: 4551
- Stories: 4508
- Clusters: 4478
- LLM: {'status': 'ok', 'calls': 165, 'ok': 165, 'errors': 0, 'skipped': 0, 'by_kind': {'ai_relevance': 74, 'importance': 60, 'output_cleanup': 20}, 'stages': {'enrichment': {'status': 'ok', 'calls': 11, 'ok': 11, 'errors': 0, 'skipped': 0, 'backlog': {'embeddings': {'before': 20, 'remaining': 0}, 'summaries': {'before': 20, 'remaining': 10}}}, 'publish': {'status': 'ok', 'calls': 154, 'ok': 154, 'errors': 0, 'skipped': 0, 'by_kind': {'ai_relevance': 74, 'importance': 60, 'output_cleanup': 20}, 'by_model': {'openai/gpt-4.1-mini': 154}, 'backlog': {'ai_relevance': {'before': 74, 'remaining': 0}, 'importance': {'before': 0, 'remaining': 0}, 'output_cleanup': {'before': 20, 'remaining': 0}}, 'backlog_remaining': 0}}, 'backlog': {'embeddings': {'before': 20, 'remaining': 0}, 'summaries': {'before': 20, 'remaining': 10}, 'ai_relevance': {'before': 74, 'remaining': 0}, 'importance': {'before': 0, 'remaining': 0}, 'output_cleanup': {'before': 20, 'remaining': 0}}, 'backlog_remaining': 10}

## LLM Calls
- Total: 165
- Enrichment: 11
- Publish: 154

## Enrichment Backlog
- Remaining: 10
- embeddings: 0
- summaries: 10
- ai_relevance: 0
- importance: 0
- output_cleanup: 0

## Stage Timings (seconds)
- load_sources_and_state: 0.04
- ingestion: 29.76
- normalize: 0.20
- dedupe: 0.13
- llm_enrich: 22.84
- cluster: 0.28
- score: 0.04
- write_intermediate_outputs: 0.60
- publish: 732.01
- persist_llm_cache: 0.28