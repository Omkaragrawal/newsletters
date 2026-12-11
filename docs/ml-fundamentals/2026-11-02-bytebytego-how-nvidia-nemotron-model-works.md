---
title: "How Nvidia's New Nemotron Model Works"
source: "ByteByteGo"
date: 2026-11-02
topic: ml-fundamentals
tags: [model-architecture, mixture-of-experts, kv-cache, speculative-decoding, quantization]
link: "https://blog.bytebytego.com/p/how-nvidias-new-nemotron-model-works"
---

## Summary

An explainer on how Nvidia built the Nemotron 3 family to keep model capacity high while cutting compute and memory per token, which matters for agents that make dozens of model calls per task. It covers where a transformer spends resources (attention, feed-forward, KV cache), then the techniques Nemotron combines: hybrid Mamba + attention layers, sparse mixture-of-experts, grouped-query attention, multi-token prediction for speculative decoding, and NVFP4 quantization with distillation. It ends with the larger Super and Ultra models and LatentMoE.

## Key takeaways

- Attention cost: processing a prompt grows quadratically with length; with a KV cache, each new generated token costs linear work but the cache keeps growing in memory.
- Mamba layers keep a fixed-size state updated per token, so per-token cost and memory don't grow with history; the trade-off is less precise recall of distant content. Nemotron interleaves Mamba with a few attention layers that keep KV caches for exact long-range lookups.
- MoE: the Lightning model has ~30B total parameters but activates ~3B per token (128 routed experts per layer, 6 chosen per token). Total parameters still set hosting memory.
- Grouped-query attention with 32 query heads sharing 2 KV heads shrinks KV cache size while keeping multiple ways to query context.
- Training pipeline: pretraining (broad mix shifting toward high-quality data), SFT with loss on assistant tokens only, then GRPO reinforcement learning against verifiers (math answers, code tests, schema checks).
- Multi-token prediction heads draft several tokens that the main model verifies in one pass (speculative decoding), cutting sequential passes.
- NVFP4 (4-bit floats, FP8 scale per 16 values plus a tensor scale) with quantization-aware distillation shrinks the checkpoint from ~66 GB (BF16) to ~22 GB.

## Worth learning next

- How hybrid state-space/attention models change KV-cache sizing and serving costs compared with pure transformers.
- Speculative decoding and MoE support in vLLM for self-hosted inference.
