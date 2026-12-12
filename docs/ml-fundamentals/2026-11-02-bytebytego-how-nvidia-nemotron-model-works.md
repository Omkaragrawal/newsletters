---
title: "How Nvidia's New Nemotron Model Works"
source: "ByteByteGo"
date: 2026-11-02
topic: ml-fundamentals
tags: [model-architecture, mixture-of-experts, kv-cache, speculative-decoding, quantization]
link: "https://blog.bytebytego.com/p/how-nvidias-new-nemotron-model-works"
gmail_thread: "1a19d1d207df0079"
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

## Links

- [Inside NVIDIA Nemotron 3: Techniques, Tools, and Data That Make It Efficient and Accurate](https://developer.nvidia.com/blog/inside-nvidia-nemotron-3-techniques-tools-and-data-that-make-it-efficient-and-accurate/) — NVIDIA's developer blog post, cited for the architecture, Mamba/MoE cost and multi-token prediction diagrams. It introduces the open Nemotron 3 family (hybrid Mamba-Transformer layers with MoE routing and a 1M-token context), RL post-training across interactive environments, the 30B-total, 3B-active Nano model, and the open pretraining, post-training, RL and safety datasets and NeMo tools released with it.
- [NVIDIA Nemotron 3 family white paper](https://research.nvidia.com/labs/nemotron/files/NVIDIA-Nemotron-3-White-Paper.pdf) — NVIDIA's overview of the Nano, Super and Ultra models for agentic, reasoning and chat use. It covers the hybrid MoE design that mixes Mamba-2 and attention layers for throughput, context up to 1M tokens, and multi-environment RL for tool use and adjustable reasoning budgets.
- [Nemotron 3 Super: Open, Efficient MoE Hybrid Mamba-Transformer Model](https://research.nvidia.com/labs/nemotron/files/NVIDIA-Nemotron-3-Super-Technical-Report.pdf) — Technical report for the 120B-total, 12B-active Super model. It was pretrained in NVFP4 on 25 trillion tokens, uses LatentMoE and multi-token prediction layers for speculative decoding, and matches GPT-OSS-120B and Qwen3.5-122B on accuracy with up to 2.2x and 7.5x higher inference throughput.

## Packages and tools

- [NVIDIA Nemotron](https://developer.nvidia.com/nemotron) — NVIDIA's family of open models; Nemotron 3 interleaves Mamba and attention layers with mixture-of-experts routing. · area: ai-llm
- [Mamba](https://github.com/state-spaces/mamba) — State-space model layer with a fixed-size state per token, used for most of Nemotron's layers to keep long-context cost flat. · area: ai-llm

## Worth learning next

- How hybrid state-space/attention models change KV-cache sizing and serving costs compared with pure transformers.
- Speculative decoding and MoE support in vLLM for self-hosted inference.

## Source

- Issue on the web: https://blog.bytebytego.com/p/how-nvidias-new-nemotron-model-works
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a19d1d207df0079)
