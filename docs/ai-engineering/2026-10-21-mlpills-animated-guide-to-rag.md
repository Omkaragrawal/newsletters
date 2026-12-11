---
title: "An Animated Guide to RAG: How AI Finds Answers in Your Documents"
source: "Machine Learning Pills"
date: 2026-10-21
topic: ai-engineering
tags: [rag, embeddings, hybrid-search, reranking, evals]
link: "https://mlpills.substack.com/p/an-animated-guide-to-rag-how-ai-finds"
---

## Summary

A companion post to an animated video that follows one question ("How many vacation days do new employees get?") through a full RAG pipeline. Indexing loads and cleans documents while keeping metadata, splits them into chunks, and stores embeddings; answering embeds the question, retrieves passages and puts them in a prompt with instructions to cite sources and handle missing evidence. The key lesson is that when a RAG system answers wrongly, the first thing to check is what it retrieved. The post covers hybrid search and reranking as fixes, and recommends evaluating retrieval and generation separately.

## Key takeaways

- RAG has two phases: indexing (load, clean, chunk, embed, store) and answering (embed the query, retrieve, generate with context).
- Keep metadata such as source, section and date with each chunk so answers can be traced and checked.
- Chunk size is a trade-off: tiny chunks lose context, large ones bury the answer; overlap helps with facts that cross chunk boundaries.
- A pipeline can run without errors and still retrieve the wrong passages (expense policy, laptop requests) so the model never sees the answer; a stronger model will not fix that.
- Hybrid search (semantic plus keyword) helps with exact names, codes and jargon; reranking takes a second, closer look at candidate passages.
- Evaluate separately: did retrieval find the needed evidence, and did generation answer accurately from it? This shows whether the problem is in preparation, search or the final response.

## Worth learning next

- Building hybrid search (BM25 plus vectors) with Postgres full-text search and pgvector
- A retrieval-recall eval set for a RAG service, tracked separately from answer quality
