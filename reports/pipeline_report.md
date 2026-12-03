# Pipeline Report

- Timestamp: 2026-12-03T03:44:19.030572Z
- Sources configured: 95
- Raw items: 4534
- Stories: 4489
- Clusters: 4458
- LLM: {'status': 'degraded', 'calls': 441, 'ok': 436, 'errors': 5, 'skipped': 0, 'by_kind': {'ai_relevance': 200, 'importance': 165, 'output_cleanup': 50}, 'stages': {'enrichment': {'status': 'ok', 'calls': 26, 'ok': 26, 'errors': 0, 'skipped': 0, 'backlog': {'embeddings': {'before': 50, 'remaining': 0}, 'summaries': {'before': 50, 'remaining': 25}}}, 'publish': {'status': 'degraded', 'calls': 415, 'ok': 410, 'errors': 5, 'skipped': 0, 'by_kind': {'ai_relevance': 200, 'importance': 165, 'output_cleanup': 50}, 'by_model': {'openai/gpt-4.1-mini': 415}, 'backlog': {'ai_relevance': {'before': 200, 'remaining': 1}, 'importance': {'before': 0, 'remaining': 4}, 'output_cleanup': {'before': 50, 'remaining': 0}}, 'backlog_remaining': 5}}, 'backlog': {'embeddings': {'before': 50, 'remaining': 0}, 'summaries': {'before': 50, 'remaining': 25}, 'ai_relevance': {'before': 200, 'remaining': 1}, 'importance': {'before': 0, 'remaining': 4}, 'output_cleanup': {'before': 50, 'remaining': 0}}, 'backlog_remaining': 30}

## LLM Calls
- Total: 441
- Enrichment: 26
- Publish: 415

## Enrichment Backlog
- Remaining: 30
- embeddings: 0
- summaries: 25
- ai_relevance: 1
- importance: 4
- output_cleanup: 0

## Stage Timings (seconds)
- load_sources_and_state: 0.04
- ingestion: 27.71
- normalize: 0.20
- dedupe: 0.13
- llm_enrich: 52.24
- cluster: 0.27
- score: 0.05
- write_intermediate_outputs: 0.59
- publish: 2515.46
- persist_llm_cache: 0.28