---
title: "EP231: AI Terms You Need to Know"
source: "ByteByteGo"
date: 2026-10-31
topic: ai-engineering
tags: [llm-fundamentals, rag, mcp, gpu, transformers]
link: "https://blog.bytebytego.com/p/ep231-ai-terms-you-need-to-know"
gmail_thread: "1a19299754187ed0"
---

## Summary

This weekly refresher has four short explainers. It defines core AI terms (agentic AI, large reasoning models, vector databases, RAG, MCP). It traces what changed from GPT-2 to GPT-6, gives a checklist of traditional and modern AI topics for interviews, and describes how a GPU is organised. The common thread is understanding fundamentals well enough to explain how things work, when they break and what the trade-offs are, rather than knowing tools.

## Key takeaways

- An agentic system takes a goal, plans, calls tools or APIs, evaluates the results and corrects itself until the goal is met. A large reasoning model is trained to break multi-step problems into smaller steps.
- RAG feeds relevant information to the model when needed. Retrieval is often from a vector database (embeddings that represent meaning) but can also use APIs, SQL or hybrid search. MCP standardises how AI apps reach tools through MCP clients and servers.
- GPT-2 (1.5B, pre-training only) could only continue text. GPT-3 (175B) showed in-context learning from scale alone. GPT-4 added RLHF, image input and 32K context. GPT-5 added built-in reasoning tokens with an effort level, 400K context and a router. GPT-6 has about 1.05M context, async tool calling and mid-turn steering.
- AI interviews test both traditional ML fundamentals and modern topics (neural networks, transformers, RAG, post-training). Be ready to explain how each works, when it fails and its trade-offs.
- A GPU is many streaming multiprocessors (SMs). Each has a warp scheduler, CUDA cores, a register file, load/store and texture units, and L1 cache, with a shared L2 cache and memory controllers in front of high-bandwidth, high-latency global memory.
- GPUs hide memory latency with massive parallelism: while some warps wait on memory, thousands of other threads keep running.

## Links

- [EP231: AI Terms You Need to Know](https://blog.bytebytego.com/p/ep231-ai-terms-you-need-to-know) — The issue itself. Apart from a sponsor slot and a course promo it has no outbound content links; it defines core AI terms, traces GPT-2 to GPT-6, lists AI/ML interview topics and explains how GPUs hide memory latency with parallelism.

## Packages and tools

- [CUDA](https://developer.nvidia.com/cuda-toolkit) — NVIDIA's parallel computing platform; the GPU section explains CUDA cores inside streaming multiprocessors. · area: ai-llm
- [Model Context Protocol](https://modelcontextprotocol.io/) — Standard for connecting AI applications to external tools and data, defined among the key terms. · area: ai-llm
- [ChatGPT](https://chatgpt.com/) — OpenAI's assistant, cited for GPT-5's routing that decides when the model should think longer. · area: ai-llm

## Worth learning next

- Building a small MCP server in Node.js/TypeScript that exposes a backend API as tools, and connecting it to an agent.
- Hybrid retrieval for RAG (BM25 plus vectors plus reranking) in a production service, compared with vector-only search.
- GPU basics for serving LLMs: memory bandwidth, KV cache size and batching, and how they affect GPU node sizing on Kubernetes or AWS.

## Source

- Issue on the web: https://blog.bytebytego.com/p/ep231-ai-terms-you-need-to-know
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a19299754187ed0)
