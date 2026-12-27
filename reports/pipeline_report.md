# Pipeline Report

- Timestamp: 2026-12-27T04:51:26.795318Z
- Sources configured: 95
- Raw items: 3841
- Stories: 3807
- Clusters: 3776
- LLM: {'status': 'ok', 'calls': 83, 'ok': 83, 'errors': 0, 'skipped': 0, 'by_kind': {'ai_relevance': 31, 'importance': 21, 'output_cleanup': 20}, 'stages': {'enrichment': {'status': 'ok', 'calls': 11, 'ok': 11, 'errors': 0, 'skipped': 0, 'backlog': {'embeddings': {'before': 20, 'remaining': 0}, 'summaries': {'before': 20, 'remaining': 10}}}, 'publish': {'status': 'ok', 'calls': 72, 'ok': 72, 'errors': 0, 'skipped': 0, 'by_kind': {'ai_relevance': 31, 'importance': 21, 'output_cleanup': 20}, 'by_model': {'openai/gpt-6-luna': 72}, 'backlog': {'ai_relevance': {'before': 31, 'remaining': 0}, 'importance': {'before': 0, 'remaining': 0}, 'output_cleanup': {'before': 20, 'remaining': 0}}, 'backlog_remaining': 0}}, 'backlog': {'embeddings': {'before': 20, 'remaining': 0}, 'summaries': {'before': 20, 'remaining': 10}, 'ai_relevance': {'before': 31, 'remaining': 0}, 'importance': {'before': 0, 'remaining': 0}, 'output_cleanup': {'before': 20, 'remaining': 0}}, 'backlog_remaining': 10}

## LLM Calls
- Total: 83
- Enrichment: 11
- Publish: 72

## Enrichment Backlog
- Remaining: 10
- embeddings: 0
- summaries: 10
- ai_relevance: 0
- importance: 0
- output_cleanup: 0

## Stage Timings (seconds)
- load_sources_and_state: 0.02
- ingestion: 27.46
- normalize: 0.09
- dedupe: 0.08
- llm_enrich: 15.14
- cluster: 0.19
- score: 0.03
- write_intermediate_outputs: 0.40
- publish: 169.81
- persist_llm_cache: 0.22