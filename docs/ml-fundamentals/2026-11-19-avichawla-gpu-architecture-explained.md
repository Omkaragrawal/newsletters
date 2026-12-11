---
title: "GPU architecture, clearly explained"
source: "Daily Dose of Data Science"
date: 2026-11-19
topic: ml-fundamentals
tags: [gpu, llm-inference, memory-bandwidth, flash-attention]
link: "https://blog.dailydoseofds.com/p/gpu-architecture-clearly-explained"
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

## Worth learning next

- The roofline model for reasoning about inference throughput.
- Semantic cache invalidation strategies for LLM apps.
