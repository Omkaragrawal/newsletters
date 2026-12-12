---
title: "GPU architecture, clearly explained"
source: "Daily Dose of Data Science"
date: 2026-11-19
topic: ml-fundamentals
tags: [gpu, llm-inference, memory-bandwidth, flash-attention]
link: "https://blog.dailydoseofds.com/p/gpu-architecture-clearly-explained"
gmail_thread: "1a1f12714d9ad710"
---

## Summary

A short explainer on why memory bandwidth, not compute, usually limits token generation, and how the GPU's execution and memory hierarchy are organised. The issue opens with a sponsored section on a Redis product that reuses an agent's stored procedure (steps) rather than a cached answer, which is a useful contrast with semantic caching.

## Key takeaways

- At 16-bit precision each weight costs 2 bytes to read but only ~2 FLOPs to use, so single-stream decoding is bandwidth-bound.
- Batching requests lets one weight load serve several requests, raising arithmetic intensity and GPU utilisation.
- Execution hierarchy: thread, warp (32 threads issued together), thread block (cooperating warps sharing memory), streaming multiprocessor (runs blocks).
- Memory hierarchy: registers, shared memory/L1 per SM, L2 shared across SMs, then off-chip HBM holding weights and the KV cache.
- FlashAttention avoids writing the full attention-score matrix to HBM by working in tiles kept in on-chip memory.
- Semantic caches can return stale answers for changing data; caching the plan (steps) and recomputing on live data avoids that.

## Links

- [time-to-first-token](https://github.com/patchy631/time-to-first-token) — A 10-week, 30-minutes-a-day roadmap for running LLM inference in production that grows one OpenAI-compatible service through vLLM and SGLang internals, load testing, quantization, speculative decoding, KV cache eviction, disaggregated serving on Kubernetes and cost-aware routing.

## Packages and tools

- [Redis Iris](https://redis.io/iris) — Redis's real-time context engine for agents that reuses a stored procedure (the steps) instead of a cached answer (sponsored opener) · area: ai-llm
- [FlashAttention](https://github.com/Dao-AILab/flash-attention) — Attention kernel that computes attention in on-chip tiles instead of writing the full score matrix to HBM · area: ai-llm

## Worth learning next

- The roofline model for reasoning about inference throughput.
- Semantic cache invalidation strategies for LLM apps.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/gpu-architecture-clearly-explained
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a1f12714d9ad710)
