---
title: "Beyond Basic RAG: 12 Production Architectures Every AI Engineer Should Know"
source: "AI Engineering Insider"
date: 2026-10-17
topic: ai-engineering
tags: [rag, hybrid-search, reranking, retrieval, chunking]
link: "https://aiengineeringinsider.substack.com/p/beyond-basic-rag-12-production-architectures"
---

## Summary

The issue maps each production RAG pattern to the basic-RAG failure it fixes: rare codes lost in embeddings, the right chunk ranked 14th, subject-less follow-up questions, multi-document questions, chunks without enough context, permission leaks, tables lost by the parser and unchecked bad context. Patterns are grouped into ranking, query-side, index-side and control patterns. The free part covers hybrid search, reciprocal rank fusion, two-stage retrieve-and-rerank, query rewriting, query decomposition, parent-child retrieval and contextual chunk enrichment, with short Python sketches. The rule throughout: add one pattern at a time, measure it, and keep it only if the quality gain beats the added latency and cost.

## Key takeaways

- Hybrid search (BM25 plus dense vectors, same permission filter on both) fixes exact-term misses like error codes and names, and is the cheapest big win. Postgres with pgvector plus full-text search can do it.
- Merge ranked lists with reciprocal rank fusion (score = sum of 1/(k + rank), k = 60) instead of adding BM25 and cosine scores that live on different scales.
- Retrieve 50 to 200 candidates fast, then rerank with a cross-encoder and keep 5 to 10. Measure stage-one Recall@100 first, because a reranker can't recover what was never retrieved.
- Query rewriting: condense follow-ups using chat history, run multi-query variants fused with RRF, or HyDE (embed a hypothetical answer). Always keep the original query as one run and rerank against it.
- Decompose multi-hop questions into parallel or chained sub-questions with a hop limit (3 is a common default), and only route complex questions down that path.
- Parent-child retrieval: match 100 to 300 token children, return their 1,000 to 2,000 token parent sections, deduplicated. Budget the context: four 1,500-token parents add 6,000 tokens.
- Contextual enrichment prepends an LLM-written sentence situating each chunk in its document; Anthropic reported 49% fewer top-20 retrieval failures, 67% with reranking. A zero-LLM first step is prefixing the title and section path.

## Worth learning next

- Hybrid search in Postgres with pgvector and tsvector, fused with RRF
- Building a labeled query set to measure Recall@k and MRR for a RAG system
- Cross-encoder and late-interaction (ColBERT) rerankers and their latency cost
