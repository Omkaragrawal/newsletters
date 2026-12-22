---
title: "An Animated Guide to Vector Stores (and How Similarity Search Really Works)"
source: "Machine Learning Pills"
date: 2026-10-11
topic: ml-fundamentals
tags: [vector-databases, embeddings, ann-search, rag]
link: "https://mlpills.substack.com/p/an-animated-guide-to-vector-stores"
gmail_thread: "1a12b22c510bdb5a"
---

## Summary

An animated video explainer that opens up the vector database behind RAG: what is stored, how "closeness" is measured, and how approximate search avoids comparing a query against every vector.

## Key takeaways

- A vector store row is an ID, the embedding, and metadata used for filtering.
- Similar meaning means nearby points; closeness is measured by Euclidean distance, cosine similarity or dot product, which rank the same on normalised vectors.
- Brute force is exact but costs one comparison per stored vector (100 million per query at that scale); ANN search trades a little recall for speed.
- IVF clusters vectors with k-means and searches only the nearest clusters (tuned by nprobe); HNSW hops through a layered graph from long jumps to short steps.
- Memory math: 1M x 1,536-dim float32 vectors is about 6 GB; product quantization can shrink that 10x or more.
- Metadata filters and hybrid (keyword + vector) search handle exact names and codes that embeddings miss.

## Links

- [An Animated Guide to Vector Stores](https://mlpills.substack.com/p/an-animated-guide-to-vector-stores) — The post itself; the video is on the author's YouTube channel. (not read: from issue text)

## Packages and tools

- [FAISS](https://github.com/facebookresearch/faiss) — Meta's similarity-search library; the video shows a 3-line HNSW example. · area: databases
- [pgvector](https://github.com/pgvector/pgvector) — Vector similarity search inside Postgres. · area: databases
- [Qdrant](https://qdrant.tech/) — Open-source vector database. · area: databases
- [Milvus](https://milvus.io/) — Open-source distributed vector database. · area: databases
- [Chroma](https://www.trychroma.com/) — Lightweight embedding database. · area: databases
- [Weaviate](https://weaviate.io/) — Open-source vector database with hybrid search. · area: databases
- [Pinecone](https://www.pinecone.io/) — Managed vector database. · area: databases

## Worth learning next

- pgvector's HNSW and IVFFlat indexes and their tuning knobs, since Postgres is already in a typical Node.js backend.
- Measuring recall@k for your own ANN index settings.

## Source

- Issue on the web: https://mlpills.substack.com/p/an-animated-guide-to-vector-stores
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a12b22c510bdb5a)
