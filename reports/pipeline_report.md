# Pipeline Report

- Timestamp: 2027-01-02T05:25:01.125694Z
- Sources configured: 95
- Raw items: 5263
- Stories: 4756
- Clusters: 4722
- LLM: {'status': 'ok', 'calls': 188, 'ok': 188, 'errors': 0, 'skipped': 0, 'by_kind': {'ai_relevance': 79, 'importance': 78, 'output_cleanup': 20}, 'stages': {'enrichment': {'status': 'ok', 'calls': 11, 'ok': 11, 'errors': 0, 'skipped': 0, 'backlog': {'embeddings': {'before': 20, 'remaining': 0}, 'summaries': {'before': 20, 'remaining': 10}}}, 'publish': {'status': 'ok', 'calls': 177, 'ok': 177, 'errors': 0, 'skipped': 0, 'by_kind': {'ai_relevance': 79, 'importance': 78, 'output_cleanup': 20}, 'by_model': {'openai/gpt-6-luna': 177}, 'backlog': {'ai_relevance': {'before': 79, 'remaining': 0}, 'importance': {'before': 0, 'remaining': 0}, 'output_cleanup': {'before': 20, 'remaining': 0}}, 'backlog_remaining': 0}}, 'backlog': {'embeddings': {'before': 20, 'remaining': 0}, 'summaries': {'before': 20, 'remaining': 10}, 'ai_relevance': {'before': 79, 'remaining': 0}, 'importance': {'before': 0, 'remaining': 0}, 'output_cleanup': {'before': 20, 'remaining': 0}}, 'backlog_remaining': 10}

## LLM Calls
- Total: 188
- Enrichment: 11
- Publish: 177

## Enrichment Backlog
- Remaining: 10
- embeddings: 0
- summaries: 10
- ai_relevance: 0
- importance: 0
- output_cleanup: 0

## Stage Timings (seconds)
- load_sources_and_state: 0.03
- ingestion: 26.94
- normalize: 0.17
- dedupe: 0.10
- llm_enrich: 25.91
- cluster: 0.22
- score: 0.03
- write_intermediate_outputs: 0.47
- publish: 465.65
- persist_llm_cache: 0.20