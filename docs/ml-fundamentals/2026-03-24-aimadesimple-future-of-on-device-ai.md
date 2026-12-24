---
title: "The Future of On-Device AI"
source: "Artificial Intelligence Made Simple"
date: 2026-03-24
topic: ml-fundamentals
tags: [on-device-ai, kv-cache, memory-bandwidth, small-models, distillation, llm-inference]
link: "https://www.artificialintelligencemadesimple.com/p/the-future-of-on-device-ai"
gmail_thread: "19d1ea1391c83bfb"
---

## Summary

A long, free deep dive on why on-device LLMs still mostly do parlour tricks and how Liquid AI's LFM2 gets around it. The argument: weights fit on a phone, but decode is bound by memory bandwidth, and the transformer's KV cache grows with every token until it outweighs the weights. The post explains prefill vs decode, arithmetic intensity and the roofline model, compares alternatives (state-space models, linear attention, cache compression, convolutions), then dissects LFM2's hybrid of gated short convolutions and a few grouped-query attention layers, the STAR hardware-in-the-loop architecture search, and the distillation and post-training recipe. It ends with open problems for edge AI.

## Key takeaways

- Decode is bandwidth-bound, not compute-bound: single-token decode at INT4 does about 4 FLOPs per byte moved, while an H100 is built for about 295, so it runs near 1.4% of peak. A phone has about 49x less bandwidth (around 77 GB/s vs 3,350 GB/s) and can't batch, so a faster chip with the same memory bus gives no speedup.
- Every decode step pays two bills: loading all weights (about 500 MB per token for a 1B INT4 model) and reading the KV cache, which grows. Llama 3.2 1B adds 16 KB per token: 65 MB at 4K context, 524 MB at 32K (larger than the weights), about 2 GB at 128K.
- KV bytes per token = 2 x attention layers x KV head groups x head dimension x bytes per element; architects fix everything except sequence length. Fewer attention layers and grouped-query sharing are the levers.
- LFM2 1.2B uses 10 gated short-convolution blocks (local syntax, no cache) and 6 grouped-query attention blocks (global retrieval): about 192 MB of cache at 32K vs 524 MB, and 719 MB total memory running a full 32K context at about 70 tokens/s on a Galaxy S25 CPU.
- Every alternative gives something up: SSMs have constant memory but compound quantisation error badly at INT4; linear attention blurs token associations; cache compression (60 to 90% smaller) slows growth but doesn't stop it; convolutions are blind beyond their window.
- Optimise against real hardware, not proxy metrics: STAR evolved architectures on actual phones and laptops and rejected every SSM variant, because convolutions map to native SIMD instructions while Mamba-style ops with similar FLOPs don't.
- Distillation from a 7B teacher stored only the top-32 logits per token (about 2,000x less storage), with a loss split into "membership" (mass on the top 32, no temperature) and "ranking within the top 32" (with temperature) to avoid instability. LFM2.5 1.2B matches or beats Qwen3 1.7B, a model with 42% more parameters.
- Trade-off: hybrids like this lose to full transformers on exact citation across 100K-token documents but win for on-device chat, summarisation, tool use and ambient input where most tokens are noise.

## Links

The mail's links are tracking redirects, mostly to subscription pages and the author's older posts; the companion deep dive below is already in this knowledge base.

- [How Long Context Inference Is Rewriting the Future of Transformers](https://www.artificialintelligencemadesimple.com/p/how-long-context-inference-is-rewriting) — The author's earlier deep dive on SSMs, linear attention and cache compression that this post builds on; see the note [Long-context inference is rewriting transformers](../ai-engineering/2026-03-09-aimadesimple-long-context-inference-rewriting-transformers.md). (not read: fetch limit)

## Packages and tools

- [Liquid AI LFM2](https://huggingface.co/LiquidAI) — Liquid AI's open small hybrid models (convolution plus grouped-query attention) built for phones and laptops. · area: ai-llm

## Worth learning next

- Work out KV-cache memory and bandwidth for a model you serve, and when it outgrows the weights.
- Grouped-query attention, quantisation (INT4/INT8) and why batching changes inference economics in the cloud but not on devices.

## Source

- Issue on the web: https://www.artificialintelligencemadesimple.com/p/the-future-of-on-device-ai
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19d1ea1391c83bfb)
