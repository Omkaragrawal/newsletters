---
title: "Prefix-Aware LLM Routing, clearly explained"
source: "Daily Dose of Data Science"
date: 2026-10-30
topic: ai-engineering
tags: [llm-routing, prefix-caching, kv-cache, vllm, load-balancing, llm-inference]
link: "https://blog.dailydoseofds.com/p/prefix-aware-llm-routing-clearly"
---

## Summary

When LLM serving scales out, each replica keeps its own KV cache, so a cache-blind router often sends a follow-up turn to a GPU that must recompute the whole shared prefix. The issue explains how prefix-aware routers (llm-d, NVIDIA Dynamo) hash prompts block by block, keep a small block-to-worker index updated by KV events, and weigh cache hits against load. In llm-d's benchmark, precise prefix-aware routing cut p90 time to first token from 92.6s (random) to 0.54s and roughly doubled throughput. It also covers why LLM inference differs from regular ML inference, and an RLVR text-to-SQL example where the verifier has to encode correctness.

## Key takeaways

- vLLM caches KV in 16-token blocks; each block's hash chains its parent's hash, so a matching block hash implies the whole prefix before it matched.
- The router stores only hashes, not tensors: about 339 KB of index for a 365 GB KV pool in llm-d's DeepSeek-R1 example.
- Workers publish block-created/evicted events (over ZMQ in llm-d) so routing is precise rather than guessed from routing history (approximate: 31.1s p90 vs precise 0.54s).
- Pure load-aware routing did no better than random (94.9s), because every request still recomputed its prefix.
- Dynamo scores cost = (prefill blocks - cached blocks) + decode load, accepting some recomputation to avoid hot GPUs; cache credit is a tunable trade-off between TTFT and inter-token latency.
- Any early change in the prompt (e.g. a timestamp in the system prompt) changes every later block hash, so keep stable content first and variable content last.
- LLM serving needs continuous batching, prefill/decode disaggregation, PagedAttention and expert parallelism for MoE, unlike simple round-robin over replicated ML models. For RLVR, layer verifiers so correctness (matching result rows) outranks speed.

## Worth learning next

- Running vLLM on Kubernetes with llm-d or a gateway that does KV-cache-aware routing instead of round-robin Services.
- Designing prompts in Node.js LLM apps for cache hits (stable system prompt and tools first).
