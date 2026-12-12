---
title: "How Embeddings Actually Work"
source: "The Coding Gopher"
date: 2026-11-30
topic: ai-engineering
tags: [embeddings, vector-search, pgvector, rag, postgres]
link: "https://thecodinggopher.substack.com/p/how-embeddings-actually-work"
gmail_thread: "1a2291c8daffb67a"
---

## Summary

A practical explainer of text embeddings: what the fixed-length vectors are, how contrastive training places similar meanings close together, how cosine similarity compares them, and how to build semantic search and RAG on Postgres with pgvector. It ends with the production issues that usually bite (storage, re-embedding, exact-match weakness, chunking).

## Key takeaways

- Output size is fixed per model (e.g. 1,536 for text-embedding-3-small, 3,072 for -large, 384 for all-MiniLM-L6-v2), whatever the input length.
- Sentence embedding models are transformers trained contrastively on matching pairs and pool token outputs into one vector; that is different from an LLM's per-token input embeddings.
- For unit-normalised vectors cosine similarity equals the dot product, which keeps search cheap.
- Exact search is O(N); beyond a few hundred thousand vectors use an ANN index such as HNSW. pgvector supports `CREATE INDEX ... USING hnsw (embedding vector_cosine_ops)` and the `<=>` cosine-distance operator.
- 1M chunks x 1,536 floats x 4 bytes is about 6 GB before the index; the `dimensions` parameter can shrink vectors at a small quality cost.
- Store the model name with each vector (changing models means re-embedding everything), and use hybrid search with BM25 for IDs, error codes and exact phrases.

## Links

- [How Embeddings Actually Work](https://thecodinggopher.substack.com/p/how-embeddings-actually-work) — The post itself; it has no outbound content links, and the web copy is marked paid, so it was read in full from the email. It covers fixed-length embedding vectors, contrastive training, cosine similarity as a dot product for unit vectors, a pgvector schema with an HNSW index, and the production traps of storage size, re-embedding, exact-match queries and chunking.

## Packages and tools

- [pgvector](https://github.com/pgvector/pgvector) — Postgres extension adding a vector column type, distance operators such as `<=>` and HNSW indexes; the post uses it for semantic search without a separate vector database. · area: databases-orms
- [PostgreSQL](https://www.postgresql.org/) — Relational database the post builds semantic search and RAG retrieval on. · area: databases-orms
- [OpenAI embeddings (text-embedding-3-small, text-embedding-3-large)](https://platform.openai.com/docs/guides/embeddings) — Hosted embedding models returning 1,536 and 3,072 dimensions, with a dimensions parameter to return shorter vectors. · area: ai-llm
- [all-MiniLM-L6-v2](https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2) — Popular open-source sentence-transformers embedding model that outputs 384-dimensional vectors. · area: ai-llm
- [word2vec](https://code.google.com/archive/p/word2vec/) — The 2013 word-vector model cited as the early example where king - man + woman lands near queen. · area: ai-llm

## Worth learning next

- pgvector HNSW tuning (`m`, `ef_construction`, `ef_search`) and hybrid search in Postgres with full-text search plus reciprocal rank fusion.
- Chunking strategies (overlap, keeping headings with content) and how to evaluate retrieval quality.

## Source

- Issue on the web: https://thecodinggopher.substack.com/p/how-embeddings-actually-work
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a2291c8daffb67a)
