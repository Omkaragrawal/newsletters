---
title: "The Real Cost of Running AI"
source: "Artificial Intelligence Made Simple"
date: 2026-02-19
topic: ai-engineering
tags: [inference, kv-cache, inference-economics, transformers, gpu, edge-ai]
link: "https://www.artificialintelligencemadesimple.com/p/the-real-cost-of-running-ai"
gmail_thread: "19c74dfa73727db7"
---

## Summary

Devansh derives the cost of LLM inference from first principles: how self-attention is built from matrix multiplies, the exact FLOPs per transformer layer, why prefill and decode sit in opposite hardware regimes, how the KV cache caps concurrency, and how this collapses into cost per token and an edge-versus-cloud crossover. The thesis is that two numbers drive inference economics, bytes of KV cache per token and bytes of weights loaded per decode step, and that every recent architecture trick (GQA, MoE, sliding window, hybrid attention/SSM) is an attempt to move one of them.

## Key takeaways

- One transformer layer costs about 24nd² + 4n²d FLOPs (n = tokens, d = model width): attention projections 8nd², the SwiGLU MLP 16nd², and the quadratic score plus value-aggregation terms 4n²d. The quadratic part crosses over at n = 2d (4K tokens for d = 2048) and is ~73% of compute at 32K and ~92% at 128K.
- Prefill is compute-bound (arithmetic intensity grows with prompt length, ~4096 FLOPs/byte at 4K); decode is memory-bound at ~1-4 FLOPs/byte versus an H100 ridge point of ~295, so the GPU runs near 1% of peak while users wait. That is why output tokens are priced higher than input tokens, and why more FLOPs do not speed up decode.
- KV cache size = 2 × attention layers × KV heads × head dim × tokens × bytes per value: ~16 KB per token for a 1B-class model with GQA at INT8. At 32K context one user's cache (~512 MB) nears the INT4 weights; doubling context halves concurrent users.
- GQA is an economic compromise: Llama 3.2 shares 8 KV heads across 32 query heads, a 4x smaller cache for little quality loss. FlashAttention cuts memory traffic by tiling into SRAM but leaves the quadratic FLOP count unchanged. MoE cuts active FLOPs (Mixtral 8x7B: 47B parameters, ~13B-class speed) but not the memory footprint.
- Decode speed ≈ memory bandwidth ÷ bytes moved per token: ~2.7 ms per token for ~9 GB on an H100 (3,350 GB/s), ~150-220 tokens/s in practice. The summary quotes a raw compute floor of ~$0.004 per million tokens for a tuned 14B-class deployment versus $0.30-$1.25 API prices (note: the body's single-stream example, $2.50 per GPU-hour at ~185 tokens/s, works out to ~$0.0000038 per token, about $3.8 per million, so the floor depends heavily on batching). Utilisation (10% vs 30% is a 3x swing) matters more than most model tweaks.
- On-device inference wins as usage grows: per-token costs are comparable at 100M MAU, but at 500 requests per user per month on-device is ~11x cheaper and flat, which is what makes always-on assistants viable. Phones need architecturally smaller models, not just INT4-quantised 7B ones.
- Agentic workloads inflate context and will push more deployments into KV cache overflow, hurting unit economics.

## Links

- [GQA: Training Generalized Multi-Query Transformer Models from Multi-Head Checkpoints](https://arxiv.org/abs/2305.13245) — The grouped-query attention paper the article cites for sharing KV heads across query heads to shrink the cache. (not read: fetch limit)

## Packages and tools

- [FlashAttention](https://github.com/Dao-AILab/flash-attention) — IO-aware attention kernel that tiles computation into on-chip SRAM to avoid materialising the n×n matrix; same FLOPs, far less memory traffic. · area: ai-llm

## Worth learning next

- Roofline analysis for your own model serving: compute bytes moved per token and the batch size where decode stops being memory-bound.
- KV cache management in serving engines (paged attention in vLLM, prefix caching) and how context length limits concurrency.
- When to use small on-device or self-hosted models versus API calls for high-volume features.

## Source

- Issue on the web: https://www.artificialintelligencemadesimple.com/p/the-real-cost-of-running-ai
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19c74dfa73727db7)
