# Pipeline Report

- Timestamp: 2026-12-31T11:49:51.568445Z
- Sources configured: 95
- Raw items: 5713
- Stories: 4755
- Clusters: 4718
- LLM: {'status': 'ok', 'calls': 471, 'ok': 471, 'errors': 0, 'skipped': 0, 'by_kind': {'ai_relevance': 199, 'importance': 196, 'output_cleanup': 50}, 'stages': {'enrichment': {'status': 'ok', 'calls': 26, 'ok': 26, 'errors': 0, 'skipped': 0, 'backlog': {'embeddings': {'before': 50, 'remaining': 0}, 'summaries': {'before': 50, 'remaining': 25}}}, 'publish': {'status': 'ok', 'calls': 445, 'ok': 445, 'errors': 0, 'skipped': 0, 'by_kind': {'ai_relevance': 199, 'importance': 196, 'output_cleanup': 50}, 'by_model': {'openai/gpt-6-luna': 445}, 'backlog': {'ai_relevance': {'before': 199, 'remaining': 0}, 'importance': {'before': 0, 'remaining': 0}, 'output_cleanup': {'before': 50, 'remaining': 0}}, 'backlog_remaining': 0}}, 'backlog': {'embeddings': {'before': 50, 'remaining': 0}, 'summaries': {'before': 50, 'remaining': 25}, 'ai_relevance': {'before': 199, 'remaining': 0}, 'importance': {'before': 0, 'remaining': 0}, 'output_cleanup': {'before': 50, 'remaining': 0}}, 'backlog_remaining': 25}

## LLM Calls
- Total: 471
- Enrichment: 26
- Publish: 445

## Enrichment Backlog
- Remaining: 25
- embeddings: 0
- summaries: 25
- ai_relevance: 0
- importance: 0
- output_cleanup: 0

## Stage Timings (seconds)
- load_sources_and_state: 0.02
- ingestion: 27.68
- normalize: 0.17
- dedupe: 0.10
- llm_enrich: 33.69
- cluster: 0.20
- score: 0.03
- write_intermediate_outputs: 0.54
- publish: 1075.07
- persist_llm_cache: 0.25