---
title: "Why Your RAG System Is Only as Good as Its Translator Model"
source: "ByteByteGo"
date: 2026-09-02
topic: ai-engineering
tags: [rag, embeddings, vector-search, retrieval, migration]
link: "https://blog.bytebytego.com/p/how-to-shrink-a-language-model-without"
gmail_thread: "1a062c3a5fbf0fd5"
---

## Summary

Argues that a RAG system's quality is capped by its embedding model, because retrieval decides what the language model ever sees. It walks through indexing and retrieval phases, how embeddings enable search by meaning, the ways "related" passages fail to answer a question, why a stronger LLM can't fix missed retrieval, how to choose an embedding model, why switching models later means re-embedding everything, and how Matryoshka embeddings let you trade vector size for precision. (The web URL slug looks reused from an earlier post but is the one the email gives.)

## Key takeaways

- Debug retrieval before prompts: inspect the retrieved chunks first, since "answer only from the documents" can't make a missing document appear.
- Semantic similarity is not answerability. Watch for same topic but different question, same words but different entity (billing vs email address), negation ("can" vs "cannot"), near-duplicate old and new policy versions, numbers that differ (30 vs 60 days), domain terms ("capture" in payments) and multi-part questions that need several passages.
- Use metadata filters and version rules to exclude superseded documents; embeddings can't tell which version is authoritative.
- Pick embedding models on your own question-to-passage retrieval tests, plus language support, dimensions (storage cost), max input length, indexing and query latency; don't trust leaderboard scores alone, and don't make chunks huge just because the model accepts 8K tokens.
- Each model has its own vector space, so a model change means re-embedding the corpus into a new index, run blue-green with a rollback path. Keep original chunks as the source of truth with stable IDs, content hashes, and records of model name, version, dimension, normalisation and chunking version.
- Matryoshka embeddings are useful at prefix lengths (256, 512, 1024): store a short prefix in the fast index and the full vector elsewhere, or search on the short prefix and rerank finalists with full vectors.

## Links

- [Why Your RAG System Is Only as Good as Its Translator Model](https://blog.bytebytego.com/p/how-to-shrink-a-language-model-without) — The article on the web; it has no outbound content links beyond a sponsor.

## Worth learning next

- Build a small retrieval eval set (question, expected chunk) for a pgvector-backed Node.js RAG service and track recall@k across embedding models.
- Blue-green re-indexing for vector stores, mirroring zero-downtime database migrations.

## Source

- Issue on the web: https://blog.bytebytego.com/p/how-to-shrink-a-language-model-without
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a062c3a5fbf0fd5)
