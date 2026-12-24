---
title: "RAG - A Deep Dive"
source: "System Design One"
date: 2026-03-23
topic: ai-engineering
tags: [rag, embeddings, vector-search, retrieval, agentic-rag]
link: "https://newsletter.systemdesign.one/p/how-rag-works"
gmail_thread: "19d1abba108e7337"
---

## Summary

Guest author Eric Roby explains retrieval-augmented generation from first principles. It starts with why LLMs need it (frozen training knowledge, hallucination, the cost and "lost in the middle" weakness of stuffing long context, and the staleness and expense of fine-tuning), then walks through the offline ingestion pipeline and the online retrieval and generation pipeline. It compares RAG with fine-tuning and long context, contrasts traditional and agentic RAG, and lays out a multi-step production pipeline. The mail is a teaser and stops at the limitations section.

## Key takeaways

- More context is not more accuracy: in Liu et al.'s multi-document QA tests, accuracy for some models fell to about 25% when the key fact sat in the middle of 20 documents. Retrieve 5 to 20 relevant chunks instead of dumping everything.
- Ingestion is load, chunk, embed, store, and tag metadata (source, timestamp, category, access control); chunking is the highest-leverage step, and metadata later drives filtering, attribution and security.
- Query and documents must be embedded with the same model so they share one vector space.
- Hybrid retrieval: run sparse keyword search (TF-IDF/BM25 style) and dense vector search, merge with Reciprocal Rank Fusion, then re-rank with a cross-encoder that reads query and document together.
- Fine-tuning and RAG are complementary: fine-tune for behaviour, style and output format (for example a fixed JSON shape), use RAG for current knowledge.
- Production pipelines add intent parsing, query rewriting, optional live web search, and reranking/filtering around retrieval; agentic RAG lets an agent decide whether, where and how many times to retrieve.
- Hallucination rates range from about 1% on simple summarisation to over 58% on complex tasks.

## Links

The mail's links are tracking redirects or sponsor and author-promo links; the post cites these papers by name.

- [Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks (Lewis et al., 2020)](https://arxiv.org/abs/2005.11401) — The paper that defined RAG as parametric memory (a seq2seq model) plus non-parametric memory (a dense index searched by a neural retriever). (not read: fetch limit)
- [Lost in the Middle: How Language Models Use Long Contexts (Liu et al.)](https://arxiv.org/abs/2307.03172) — Shows a U-shaped accuracy curve: models use information at the start and end of a long context far better than in the middle. (not read: fetch limit)

## Packages and tools

- [langchain](https://www.npmjs.com/package/langchain) — LLM app framework with ready-made document loaders for RAG ingestion. · area: ai-llm
- [llamaindex](https://www.npmjs.com/package/llamaindex) — Data framework for RAG with connectors, indexing and retrieval. · area: ai-llm

## Worth learning next

- Build hybrid search (BM25 plus pgvector or OpenSearch k-NN) with RRF in a Node.js service, then add a cross-encoder re-ranker.
- Chunking strategies and how to evaluate retrieval quality (recall@k, groundedness).

## Source

- Issue on the web: https://newsletter.systemdesign.one/p/how-rag-works
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19d1abba108e7337)
