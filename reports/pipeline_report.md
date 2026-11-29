# Pipeline Report

- Timestamp: 2026-11-29T02:51:23.446163Z
- Sources configured: 95
- Raw items: 4588
- Stories: 4556
- Clusters: 4528
- LLM: {'status': 'degraded', 'calls': 386, 'ok': 384, 'errors': 2, 'skipped': 0, 'by_kind': {'ai_relevance': 176, 'importance': 135, 'output_cleanup': 49}, 'stages': {'enrichment': {'status': 'ok', 'calls': 26, 'ok': 26, 'errors': 0, 'skipped': 0, 'backlog': {'embeddings': {'before': 50, 'remaining': 0}, 'summaries': {'before': 50, 'remaining': 25}}}, 'publish': {'status': 'degraded', 'calls': 360, 'ok': 358, 'errors': 2, 'skipped': 0, 'by_kind': {'ai_relevance': 176, 'importance': 135, 'output_cleanup': 49}, 'by_model': {'openai/gpt-4.1-mini': 360}, 'backlog': {'ai_relevance': {'before': 176, 'remaining': 0}, 'importance': {'before': 1, 'remaining': 2}, 'output_cleanup': {'before': 49, 'remaining': 0}}, 'backlog_remaining': 2}}, 'backlog': {'embeddings': {'before': 50, 'remaining': 0}, 'summaries': {'before': 50, 'remaining': 25}, 'ai_relevance': {'before': 176, 'remaining': 0}, 'importance': {'before': 1, 'remaining': 2}, 'output_cleanup': {'before': 49, 'remaining': 0}}, 'backlog_remaining': 27}

## LLM Calls
- Total: 386
- Enrichment: 26
- Publish: 360

## Enrichment Backlog
- Remaining: 27
- embeddings: 0
- summaries: 25
- ai_relevance: 0
- importance: 2
- output_cleanup: 0

## Stage Timings (seconds)
- load_sources_and_state: 0.03
- ingestion: 28.01
- normalize: 0.14
- dedupe: 0.10
- llm_enrich: 40.03
- cluster: 0.21
- score: 0.04
- write_intermediate_outputs: 0.56
- publish: 1672.53
- persist_llm_cache: 0.33