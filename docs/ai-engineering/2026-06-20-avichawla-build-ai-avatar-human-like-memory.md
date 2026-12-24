---
title: "[Hands-on] Build Your Own AI Avatar With Human-like Memory"
source: "Daily Dose of Data Science (Avi Chawla)"
date: 2026-06-20
topic: ai-engineering
tags: [agent-memory, knowledge-graphs, graph-rag, mcp, rag]
link: "https://blog.dailydoseofds.com/p/hands-on-build-your-own-ai-avatar-825"
gmail_thread: "19ee19798ec1a8ab"
---

## Summary

A video walkthrough (code open-sourced) of a real-time talking AI avatar whose memory is a knowledge graph built with Zep's open-source Graphiti. The pitch is that naive RAG is fast but treats chunks as unrelated, while classic GraphRAG understands relations but is too slow for live conversation; Zep's retrieval avoids full graph search and uses small fine-tuned embedding and reranking models plus S3-backed hot caches. The second half recaps nine MCP projects the newsletter has built before. An AWS Strands Agents sponsor slot at the top is left out.

## Key takeaways

- Graph memory can be fast enough for real-time voice if retrieval avoids full graph traversal: Zep reports under 10 ms embedding and under 50 ms reranking with fine-tuned Qwen3 and Gemma models.
- Instead of a dedicated vector database, dense-vector and BM25 search can run over S3 with hot caching, which cuts infrastructure for agent memory.
- Graphiti is Apache 2.0, so the knowledge-graph memory layer can be self-hosted.
- Recurring MCP patterns from the recap: agentic RAG that falls back to web search, a shared memory layer across Claude Desktop and Cursor, one MCP server fronting 200+ data sources (MindsDB), and local deep-research agents.

## Links

- [Build your own AI avatar with human-like memory](https://blog.dailydoseofds.com/p/hands-on-build-your-own-ai-avatar) — The original post and video with the full demo and code walkthrough of the avatar. (not read: fetch limit)
- [Graphiti (Zep)](https://github.com/getzep/graphiti) — Open-source library for building temporal knowledge graphs used as agent memory. (not read: fetch limit)
- [Zep: A Temporal Knowledge Graph Architecture for Agent Memory](https://arxiv.org/abs/2501.13956) — Zep's paper describing the graph-based memory design behind the retrieval system. (not read: fetch limit)

### 9 MCP projects for AI engineers (recap)

- 100% local MCP client — Building the client side of MCP (what Cursor does) entirely locally. (not read: failed)
- MCP-powered agentic RAG — Searches a vector DB and falls back to web search. (not read: failed)
- MCP-powered financial analyst — Agent that fetches and analyses stock data from Cursor or Claude Desktop. (not read: failed)
- MCP-powered voice agent — Voice agent that queries a database with web fallback. (not read: failed)
- A unified MCP server — Chat with 200+ data sources through MindsDB. (not read: failed)
- MCP-powered shared memory for Claude Desktop and Cursor — Common memory layer across both tools. (not read: failed)
- MCP-powered RAG over complex docs — RAG over documents with tables, charts and complex layouts. (not read: failed)
- MCP-powered synthetic data generator — Uses SDV to generate tabular synthetic data from Cursor. (not read: failed)
- MCP-powered deep researcher — A local alternative to ChatGPT's deep research. (not read: failed)

## Packages and tools

- [Graphiti](https://github.com/getzep/graphiti) — Temporal knowledge-graph framework for agent memory (Apache 2.0). · area: ai-llm
- [Zep](https://www.getzep.com/) — Agent memory and knowledge retrieval service built on Graphiti. · area: ai-llm
- [MindsDB](https://github.com/mindsdb/mindsdb) — Query engine exposing many data sources through one interface, used as a unified MCP server. · area: databases-orms
- [SDV](https://github.com/sdv-dev/SDV) — Synthetic Data Vault for generating realistic tabular data. · area: utilities

## Worth learning next

- Temporal knowledge graphs vs vector stores for long-lived agent memory.
- BM25 plus dense hybrid search and reranking in a Node.js retrieval service.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/hands-on-build-your-own-ai-avatar-825
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19ee19798ec1a8ab)
