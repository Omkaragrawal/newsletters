---
title: "Beyond Basic RAG: 12 Production Architectures Every AI Engineer Should Know"
source: "AI Engineering Insider"
date: 2026-10-17
topic: ai-engineering
tags: [rag, hybrid-search, reranking, retrieval, chunking]
link: "https://aiengineeringinsider.substack.com/p/beyond-basic-rag-12-production-architectures"
gmail_thread: "1a14869b3d1b3012"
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

## Links

- [Introducing Contextual Retrieval](https://www.anthropic.com/news/contextual-retrieval) — Anthropic's write-up of adding a short LLM-generated context line to every chunk before both embedding and BM25 indexing; this cut top-20 retrieval failures from 5.7% to 2.9%, and to 1.9% with a reranker.

## Packages and tools

- [Elasticsearch](https://github.com/elastic/elasticsearch) — Search engine with BM25 and vector search, one option for hybrid retrieval. · area: databases-orms
- [OpenSearch](https://github.com/opensearch-project/OpenSearch) — Open-source search fork of Elasticsearch with keyword and k-NN vector search. · area: databases-orms
- [Vespa](https://github.com/vespa-engine/vespa) — Search and ranking engine that combines text, vector and multi-stage ranking in one query. · area: databases-orms
- [Weaviate](https://github.com/weaviate/weaviate) — Vector database with built-in hybrid (BM25 plus vector) search. · area: databases-orms
- [Qdrant](https://github.com/qdrant/qdrant) — Vector database supporting dense and sparse vectors with payload filters, usable for hybrid search. · area: databases-orms
- [PostgreSQL](https://www.postgresql.org) — Relational database whose full-text search can supply the keyword half of hybrid search. · area: databases-orms
- [pgvector](https://github.com/pgvector/pgvector) — Postgres extension for vector similarity search, paired with full-text search for hybrid retrieval in one database. · area: databases-orms
- [sentence-transformers](https://www.sbert.net) — Python library for embeddings and cross-encoder rerankers, used in the sketch to rerank candidates with an MS MARCO MiniLM cross-encoder. · area: ai-llm
- [ColBERT](https://github.com/stanford-futuredata/ColBERT) — Late-interaction retrieval model that scores token-level matches, a faster alternative to full cross-encoder reranking. · area: ai-llm

## Worth learning next

- Hybrid search in Postgres with pgvector and tsvector, fused with RRF
- Building a labeled query set to measure Recall@k and MRR for a RAG system
- Cross-encoder and late-interaction (ColBERT) rerankers and their latency cost

## Source

- Issue on the web: https://aiengineeringinsider.substack.com/p/beyond-basic-rag-12-production-architectures
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a14869b3d1b3012)
