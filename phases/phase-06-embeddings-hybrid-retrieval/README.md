# Phase 6 · Embeddings, vector stores, hybrid retrieval, caching

| Hours | Plan weeks | Gate to pass |
| --- | --- | --- |
| 51 | 4 | Recall@5 on a 20-question gold set; hybrid beats dense-only |

Status of every phase: [phases/README.md](../README.md).

Study plan, resources and reading instructions: [roadmap v2, Phase 6](../../docs/roadmap-v2.md#phase-6--embeddings-vector-stores-hybrid-retrieval-and-caching). Evidence in the repo today: none yet; the folders are placeholders.

Naive vector search fails on exact queries: a search for GDPR Article 17 returns chunks that are semantically close but not the right ones. The fix is hybrid search: dense and sparse results merged with Reciprocal Rank Fusion, then reranked by a cross-encoder, which v1 calls the 2026 enterprise RAG standard. About 51 hours over 4 weeks. Tools: Qdrant, BM25, FlashRank, Redis, an embedding-evaluation script.

**Lab.** (1) Run `embedding_eval.py` on a 20-question gold set, benchmark 3 or more models and pick the winner for your domain. (2) Ingest a real document corpus: chunk it (Phase 5B), embed it, index it in Qdrant. (3) Run dense and BM25 search concurrently. (4) Merge the two lists with RRF. (5) Rerank the top 20 to a top 5 with FlashRank. (6) Cache answers in Redis. Report Recall@5 in the README.

**Gate.** Your README shows Recall@5 for three setups on the same gold set (dense only, hybrid, hybrid plus rerank). The hybrid setup wins on the exact-match questions, and a repeated query is answered from the cache. Recall@5 is the share of gold questions whose correct chunk appears in the top 5 results.

## Where the work goes

| Roadmap subsection | Folder |
| --- | --- |
| 6.1 Embedding foundations and model selection | `6.1-embeddings` |
| 6.2 Vector stores | `6.2-vector-stores` |
| 6.3 Hybrid RAG: BM25, dense, RRF and reranking | `6.3-hybrid-pipeline` |
| Lab: the hybrid RAG engine | [`projects/hybrid-rag-engine`](../../projects/hybrid-rag-engine) |

## Evidence checklist

- [ ] Lab committed (code, plus a README section on how to run it)
- [ ] Gate taken on ____ ; result and what I missed written as one line in `progress-log.md`

## Notes

_Add what tripped you up, the commands you want to remember and links to your best commits._
