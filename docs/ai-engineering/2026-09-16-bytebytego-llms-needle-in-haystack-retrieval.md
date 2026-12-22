---
title: "How LLMs Can Find a Needle in a Haystack"
source: "ByteByteGo"
date: 2026-09-16
topic: ai-engineering
tags: [rag, vector-search, hnsw, chunking, hybrid-search, embeddings]
link: "https://blog.bytebytego.com/p/how-llms-can-find-a-needle-in-a-haystack"
gmail_thread: "1a0aade09356da87"
---

## Summary

Using an employee asking whether a hotel after a cancelled flight is expensable, the article walks through the retrieval side of RAG: chunking documents, embeddings and similarity metrics, flat versus IVF versus HNSW indexes and their recall trade-offs, metadata filtering, keeping the index correct when policies change, and hybrid search plus reranking to turn candidates into supported answers.

## Key takeaways

- Chunk so each passage keeps a complete idea; splitting a rule from its exception ("only when the airline does not provide accommodation") produces confident wrong answers. Headings and small overlaps help.
- Store each vector with a chunk id, the text or its location, and metadata (document id, section, effective date, version); queries and documents must use compatible embedding models.
- Pick the metric the embedding model was designed for; with normalised vectors dot product equals cosine similarity. A 0.85 score is not an 85% chance of being right.
- Flat search is exact but O(n); IVF searches nprobe clusters (more clusters, better recall, more work); HNSW navigates a layered graph, tuned by M, ef_construction and ef_search (exploration breadth, not result count). Measure recall and evidence relevance separately.
- Post-filtering can leave too few eligible results (2 of 20 candidates match); pre-filtering is not automatically faster, and filter-aware graph traversal or an exact scan of a small eligible set may be needed.
- When a policy changes (a hotel limit going from 5,000 to 7,000 rupees), prepare the new version's chunks, then switch the active version; deleting first leaves a gap and inserting first duplicates. Metadata-only changes may not need re-embedding.
- Combine semantic and keyword search, rerank the candidates, and let the assistant say no answer exists when retrieved passages do not cover the question.

## Links

- [How LLMs Can Find a Needle in a Haystack](https://blog.bytebytego.com/p/how-llms-can-find-a-needle-in-a-haystack) — The full article on chunking, similarity metrics, vector indexes, filtering, versioned updates and reranking. (not read: from issue text)

## Worth learning next

- pgvector HNSW index parameters and filtered queries in Postgres
- Hybrid search (BM25 plus vectors) with reciprocal rank fusion
- Versioned, blue-green style re-indexing for a RAG corpus

## Source

- Issue on the web: https://blog.bytebytego.com/p/how-llms-can-find-a-needle-in-a-haystack
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0aade09356da87)
