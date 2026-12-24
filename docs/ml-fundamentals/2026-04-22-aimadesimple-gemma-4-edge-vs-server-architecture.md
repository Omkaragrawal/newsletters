---
title: "Google's Gemma 4 will Change How AI Models are Built"
source: "Artificial Intelligence Made Simple"
date: 2026-04-22
topic: ml-fundamentals
tags: [model-architecture, kv-cache, attention, mixture-of-experts, edge-ai, inference]
link: "https://www.artificialintelligencemadesimple.com/p/googles-gemma-4-will-change-how-ai"
gmail_thread: "19db2ef87b11e725"
---

## Summary

Devansh argues the real story of Gemma 4 is not its benchmarks but that one model family hides two different architectures: E2B/E4B built for phones (plenty of flash, little DRAM) and 26B/31B built for servers (plenty of HBM, paid-for FLOPs). The post walks through each design choice that follows from that flip: per-layer embeddings parked in flash, interleaved local and global attention, different grouped-query attention ratios, cross-layer KV sharing with wider MLPs, partial RoPE, a hybrid mixture-of-experts, and a 512-wide attention head that breaks FlashAttention-2 on pre-Blackwell GPUs.

## Key takeaways

- When memory is scarce (phone) you spend compute to save memory; when memory is plentiful (server) you spend memory to save compute, so one architecture can't be optimal for both.
- KV cache size is layers × KV heads × head dim × sequence length × 2; at 128K context a 7B model needs about 12.8 GB just for the cache, which is why edge Gemma attacks it three ways: 8:1 GQA everywhere, interleaved local/global attention, and 20 of 35 layers reusing an earlier layer's K/V (about 83% smaller cache at 8K).
- Cross-layer KV sharing costs quality, so shared layers double the MLP width (6,144 to 12,288): FFN outputs aren't cached, so it costs FLOPs, not memory.
- Per-layer embeddings take 46% of E2B's 5.1B parameters but live in flash as static per-token lookups, giving a narrow 1,536-dim model a fresh token-identity signal at every layer.
- Interleaving 4 or 5 sliding-window layers per global layer (windows 512 or 1024, always ending on a global layer) keeps most attention linear; the fixed ratio means the model can't add global capacity for unusually dense long-range tasks.
- Partial RoPE in global layers rotates only 25% of each 512-dim head for position and leaves 75% as pure content channels, so content still matches at 128K to 256K tokens.
- The 26B MoE routes to 8 of 128 experts (6.25% active, 3.8B of 25.2B parameters) and stays stable because an always-on dense FFN runs alongside the experts as a quality floor.
- The 512 head dimension exceeds FlashAttention-2's 256 limit, so on A100, H100 or RTX 4090 the global layers fall back to slower kernels (about 9 tok/s, roughly 14x slower) until serving stacks such as vLLM dispatch kernels per layer.

## Links

The issue has no content links beyond the post itself (the rest are subscription and social links).

## Packages and tools

- [vLLM](https://github.com/vllm-project/vllm) — LLM inference server; per-layer attention backend dispatch for Gemma 4's 512-dim heads was still open in April 2026. · area: ai-llm
- [FlashAttention](https://github.com/Dao-AILab/flash-attention) — Fused attention kernels; FA2 supports head dimensions only up to 256. · area: ai-llm

## Worth learning next

- KV cache maths and the techniques that shrink it (GQA, MLA, cross-layer sharing, sliding windows): it decides how many concurrent long-context requests a GPU can serve.
- How mixture-of-experts routing works and why a dense fallback path improves stability.
- Rotary position embeddings and long-context scaling methods (NTK scaling, partial RoPE).

## Source

- Issue on the web: https://www.artificialintelligencemadesimple.com/p/googles-gemma-4-will-change-how-ai
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19db2ef87b11e725)
