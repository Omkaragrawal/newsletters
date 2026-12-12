---
title: "RAG vs Fine-Tuning vs Long Context"
source: "The Coding Gopher"
date: 2026-11-26
topic: ai-engineering
tags: [rag, fine-tuning, long-context, prompt-caching, llm-cost]
link: "https://thecodinggopher.substack.com/p/rag-vs-fine-tuning-vs-long-context"
gmail_thread: "1a21483262fa766f"
---

## Summary

Compares the three ways to give an LLM knowledge it was not trained on: retrieval at query time, fine-tuning the weights, and putting the whole corpus in a long context window. The core rule is that fine-tuning is for behaviour while retrieval and context are for facts, and production systems usually combine all three.

## Key takeaways

- RAG gives fresh data without retraining, citations, per-user/tenant permission filtering and cheap prompts; retrieval quality is the ceiling, so use hybrid vector plus BM25 search, cross-encoder reranking, structure-aware chunking and logging of retrieved chunks.
- Fine-tuning (often LoRA adapters, well under 1% of parameters) is good for output format, tone, narrow classification/extraction/routing and making a small model good enough for one task.
- Fine-tuning is bad for facts: the model blends or invents them, cannot cite sources, must be retrained when facts change, and cannot forget a single document on request.
- Long context is simplest and thorough for one bounded set of documents, but cost scales with every token on every call, latency grows with prompt size, "lost in the middle" persists, and there is no access control.
- Prompt caching discounts repeated prefixes (typically 50-90%) but does not make long prompts free.
- Decision rule: format or tone problems, fix the prompt then fine-tune; large or changing corpus with permissions, RAG; occasional reasoning over a bounded set, long context.

## Links

- [RAG vs Fine-Tuning vs Long Context](https://thecodinggopher.substack.com/p/rag-vs-fine-tuning-vs-long-context) — The article itself; it has no outbound references. It compares retrieval, fine-tuning and long context on freshness, citations, access control, cost per query and failure modes, and ends with a decision rule: fine-tune for behaviour, retrieve or stuff context for facts, and often combine them.

## Worth learning next

- Prompt caching strategies to cut LLM API cost in a backend.
- Permission-aware retrieval (tenant filters on vector search) in a multi-tenant Node.js service.

## Source

- Issue on the web: https://thecodinggopher.substack.com/p/rag-vs-fine-tuning-vs-long-context
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a21483262fa766f)
