---
title: "How a GPU Actually Works"
source: "Daily Dose of Data Science (Avi Chawla)"
date: 2026-08-18
topic: ml-fundamentals
tags: [gpu, memory-bandwidth, inference, kv-cache, prompt-caching, llm-testing]
link: "https://blog.dailydoseofds.com/p/how-a-gpu-actually-works"
gmail_thread: "1a0118bcec2b35d8"
---

## Summary

This issue has three parts. It opens with aimock, an open-source fake LLM server whose schemas are checked daily against the real provider APIs, so CI can run offline without silently drifting. The main item previews a free deep dive on why a GPU rated near a thousand teraflops returns only a few dozen tokens per second on a 70B model: token generation is bound by memory bandwidth, not arithmetic. The last part explains why prefix caching fails for multi-document RAG and how CacheBlend (in LMCache) reuses each document's KV cache and recomputes only the few tokens that cross document boundaries.

## Key takeaways

- Decode speed is bandwidth divided by bytes: 140 GB of 16-bit weights over 3.3 TB/s of HBM is about 42 ms per token, roughly 24 tokens per second for a single request, whatever the chip's FLOPS.
- Arithmetic intensity decides the bottleneck: current GPUs break even near 300 operations per byte at 16-bit, while generating a token does about 2 operations per weight read (ratio near 1), so a single request runs about 300x below break-even and the compute units sit idle. A high utilisation reading can't tell a data-starved chip from a busy one.
- Every common inference optimisation does one of two things: more work per byte fetched (batching, kernel fusion, FlashAttention) or fewer bytes fetched (quantisation).
- Prefix caching needs a byte-identical prefix, so it misses when RAG combines documents cached separately, when document order changes, and as conversation history grows; Alibaba Cloud saw 10% of KV blocks serving 77% of hits. CacheBlend reuses every document's cache in any order and recomputes only cross-document tokens, for 2-4x faster multi-document prefill without quality loss.
- Mock LLM APIs in CI, but keep the mock honest: aimock's own CI sends a few real requests daily and compares real and fake responses against the official client type definitions, then ships a schema patch to npm when they diverge.

## Links

- [How a GPU actually works](https://www.dailydoseofds.com/p/how-a-gpu-actually-works/) — The full free issue: why GPUs use thousands of simple cores that hide memory latency, the memory ladder from registers and shared memory to L2 and HBM, the roofline break-even point and how batching, quantisation, fusion and FlashAttention map onto it. (not read: fetch limit)
- [CacheBlend: Fast LLM Serving for RAG with Cached Knowledge Fusion](https://arxiv.org/html/2405.16444v3) — The EuroSys 2025 best paper: reuse precomputed KV caches of retrieved chunks and selectively recompute a small set of tokens to restore cross-chunk attention. (not read: fetch limit)
- [Rethinking KV Caching For Production Inference](https://blog.dailydoseofds.com/p/rethinking-kv-caching-for-production) — The newsletter's breakdown of LMCache's architecture and why cache management should sit outside the inference engine. (not read: fetch limit)

## Packages and tools

- [aimock](https://github.com/CopilotKit/aimock) — Open-source mock server for LLM, MCP, A2A, AG-UI, vector DB and media APIs, with daily drift checks against real providers. · area: testing
- [LMCache](https://github.com/LMCache/LMCache) — KV cache management layer outside the inference engine, shipping CacheBlend; works with vLLM, SGLang and TensorRT-LLM. · area: ai-llm
- [vLLM](https://github.com/vllm-project/vllm) — LLM inference engine that LMCache plugs into. · area: ai-llm
- [SGLang](https://github.com/sgl-project/sglang) — LLM serving framework supported by LMCache. · area: ai-llm
- [TensorRT-LLM](https://github.com/NVIDIA/TensorRT-LLM) — NVIDIA's optimised LLM inference library supported by LMCache. · area: ai-llm

## Worth learning next

- The roofline model and how to estimate tokens per second and batch-size break-even for a model you self-host.
- Contract tests for third-party APIs in your Node.js services: record-and-replay mocks plus a scheduled live check against the real schema.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/how-a-gpu-actually-works
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0118bcec2b35d8)
