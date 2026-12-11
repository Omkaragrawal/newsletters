---
title: "RAG Explained Simply and Why Every Engineer Should Understand It"
source: "Cracking the Tech Interview"
date: 2026-10-16
topic: ai-engineering
tags: [rag, embeddings, vector-search, reranking, hybrid-search, evals]
link: "https://dglearning.substack.com/p/rag-explained-simply-and-why-every"
---

## Summary

This is a full introduction to retrieval-augmented generation for engineers. It explains the three problems RAG addresses (stale knowledge, hallucination and no access to private data) and splits the pipeline into an offline indexing phase (chunk, embed, store in a vector database) and an online query phase (embed the query, retrieve top-K chunks, add them to the prompt, generate). It compares RAG with fine-tuning, lists common production pitfalls, shows a minimal LangChain and Chroma pipeline that returns sources, and surveys advanced patterns such as hybrid search, GraphRAG, HyDE, reranking and agentic RAG. It closes by arguing that evaluation, not pipeline construction, is now the hardest part of running RAG.

## Key takeaways

- Keep indexing and query-time concerns separate, and always embed queries with the same model used for the documents.
- Use RAG when the model needs to know specific, changing facts and fine-tuning when it needs to behave differently; the two can be combined.
- Chunk on sentence, paragraph or section boundaries with roughly 10-20% overlap; fixed-size cuts lose context.
- Start with 3-5 retrieved chunks, measure, and add a cross-encoder reranker when answer quality matters more than latency.
- Hybrid search (dense vectors plus BM25, merged with reciprocal rank fusion) catches exact identifiers and error codes that embeddings miss.
- Tell the model explicitly to say it does not know when the answer is not in the context, and return sources so users can check.
- Measure retrieval recall separately from answer faithfulness with a ground-truth eval set (tools such as RAGAS), so changes to chunking or embeddings do not cause silent regressions.

## Worth learning next

- Build a small RAG service in Node.js on Postgres with pgvector, then add BM25 hybrid search and compare recall.
- Set up a retrieval eval set and track recall and faithfulness in CI when changing chunk size or embedding model.
