---
title: "Issue #148 - Classic RAG vs GraphRAG vs Agentic RAG"
source: "Machine Learning Pills"
date: 2026-11-16
topic: ai-engineering
tags: [rag, graphrag, agentic-rag, retrieval, knowledge-graphs]
link: "https://mlpills.substack.com/p/issue-148-classic-rag-vs-graphrag"
gmail_thread: "1a1e56582d50390f"
---

## Summary

A guide to choosing a retrieval approach for LLM applications. It explains the classic chunk-embed-index-retrieve pipeline, shows where it falls short (answers spread across several documents, broad "across the whole corpus" questions), and introduces GraphRAG, which stores entities and their relationships so multi-hop questions can be answered. The emailed version is cut off partway into GraphRAG, so the agentic RAG section is not included.

## Key takeaways

- Classic RAG: chunk documents, embed and index them, retrieve the top chunks for a query and pass them as context. It works well for single-fact lookups such as policy or support questions.
- Retrieval does not guarantee correctness: evidence can be incomplete, outdated or misread.
- Similarity search struggles with multi-hop questions (identity provider -> dependent services -> affected customers) and with corpus-wide summary questions.
- Before switching architecture, improve the baseline: better chunking, metadata filters, hybrid keyword + vector search, reranking, and query decomposition.
- GraphRAG represents entities (customers, services, suppliers) and relationships explicitly, so the chain linking a customer to an upstream dependency can be retrieved.

## Links

- [Issue #148 - Classic RAG vs GraphRAG vs Agentic RAG](https://mlpills.substack.com/p/issue-148-classic-rag-vs-graphrag) — The article itself; the free part explains the classic retrieval pipeline and where it breaks, then stops partway into GraphRAG, and its other links all point to the author's earlier issues.
- [Companion video](https://www.youtube.com/watch?v=7ksm1Bj5J8Y) — The video version of this issue that the article suggests watching first as an introduction to the three retrieval approaches. (not read: failed)

## Packages and tools

- [LangChain](https://github.com/langchain-ai/langchain) — Framework for building LLM applications, named in the issue's suggested hands-on RAG tutorial · area: ai-llm

## Worth learning next

- Hybrid search and reranking in a Node.js RAG service (e.g. Postgres pgvector + full-text, or OpenSearch).
- Building a small knowledge graph (Neo4j or Postgres tables) for dependency and impact questions.
- Agentic RAG: letting an agent decompose a question and issue multiple retrieval calls.

## Source

- Issue on the web: https://mlpills.substack.com/p/issue-148-classic-rag-vs-graphrag
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a1e56582d50390f)
