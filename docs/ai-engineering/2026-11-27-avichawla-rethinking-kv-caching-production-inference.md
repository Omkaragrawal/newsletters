---
title: "Rethinking KV Caching for Production LLM Inference"
source: "Daily Dose of Data Science"
date: 2026-11-27
topic: ai-engineering
tags: [kv-cache, llm-inference, prompt-caching, rag, cost-optimization]
link: "https://blog.dailydoseofds.com/p/rethinking-kv-caching-for-production-e3a"
---

## Summary

The issue argues that agentic workloads waste most of their tokens re-sending identical context (system prompts, tool definitions, documents), so cheaper per-token prices have not lowered total bills. It explains where provider prefix caching helps and where its exact-prefix rule breaks, then introduces LMCache, an open-source cache layer that runs outside the inference engine, and CacheBlend, which reuses separately cached documents by recomputing only cross-document tokens.

## Key takeaways

- A cited study found ~62% of what an agent receives per call is repeated content; agent tasks use 5-30x more tokens than a chatbot query.
- Prefix caching (e.g. ~90% discount on cached input tokens) only works for a byte-identical prefix: multi-document RAG, reordered documents and growing chat history all cause misses.
- Keep stable content (system prompt, tool definitions) at the start of the prompt and put variable content last to maximize cache hits.
- Running cache I/O inside the inference engine competes with compute; LMCache runs as a separate process sharing GPU memory, with tiered storage (GPU, CPU RAM, SSD, remote) loaded in parallel.
- Reported results: up to 14x faster TTFT and 4x faster decode versus in-process caching on a large MoE model with 50 concurrent users.
- CacheBlend recomputes only the few tokens that attend across document boundaries, giving 2-4x faster multi-document queries without quality loss.
- LMCache ships Prometheus/OpenTelemetry metrics and a Kubernetes operator, and degrades to no-cache inference if the cache process dies.

## Worth learning next

- Structuring prompts in a Node.js LLM service for provider prompt-cache hits and measuring cache hit rate.
- vLLM plus LMCache deployment on Kubernetes.
- Token cost accounting for coding agents and agent pipelines.
