---
title: "Large Language Models vs Small Language Models"
source: "ByteByteGo"
date: 2026-06-24
topic: ai-engineering
tags: [small-language-models, kv-cache, quantization, distillation, speculative-decoding, model-routing]
link: "https://blog.bytebytego.com/p/large-language-models-vs-small-language"
gmail_thread: "19efa48ec58c0c33"
---

## Summary

Small (0.5B to 14B parameters) and large (tens to hundreds of billions) language models share the same
decoder-transformer blueprint and training stages, but three constraints push them apart: where they run, what
inference costs per request, and the training budget. The article follows those constraints through architecture
(shrinking the KV cache), training (data quality, distillation, overtraining) and deployment (quantization, cache
management, hardware mapping), lists where small models fall short, and ends with the three hybrid patterns that
production systems use to combine both.

## Key takeaways

- Start from constraints, not benchmarks: deployment target, inference budget and the shape of the production request distribution decide the model; size is a consequence.
- The KV cache often dominates inference memory for long generations; grouped-query attention (e.g. 32 query heads sharing 8 KV groups) cuts it about 4x with little quality loss, sliding-window layers (Gemma 2) and cross-layer cache sharing (Apple on-device) shrink it further.
- Inference cost recurs per request while training is paid once, so small models are deliberately overtrained far past Chinchilla's ~20 tokens per parameter to save serving compute.
- Data quality can substitute for volume: Phi-1 (1.3B params, ~7B curated/synthetic tokens) matched models trained on hundreds of billions of web tokens; distillation from a larger teacher's output distribution is the other main lever.
- Quantization: 16-bit to 8-bit halves memory, 4-bit halves again; post-training quantization is quick but loses quality at low bit widths, quantization-aware training keeps quality at higher training complexity.
- Small models hit three ceilings: brittleness outside their training distribution, weaker multi-step reasoning, and a hard cap on stored world knowledge (pair them with retrieval).
- Compose models like cache tiers: a small router answers common requests and escalates hard ones, small guardrail models screen input and output, and a small drafter proposes tokens a large model verifies in batch (speculative decoding).

## Links

### References

- [Apple Intelligence Foundation Language Models Tech Report 2025](https://machinelearning.apple.com/research/apple-foundation-models-tech-report-2025) — Apple's 2025 report on its ~3B on-device and larger server models. (not read: fetch limit)
- [Apple Intelligence Foundation Language Models (2024)](https://machinelearning.apple.com/research/apple-intelligence-foundation-language-models) — The original paper on Apple's foundation model architecture and training. (not read: fetch limit)
- [Updates to Apple's on-device and server foundation language models](https://machinelearning.apple.com/research/apple-foundation-models-2025-updates) — Blog post on the 2025 model updates, including KV-cache sharing across layers. (not read: fetch limit)
- [Introducing Apple's on-device and server foundation models](https://machinelearning.apple.com/research/introducing-apple-foundation-models) — 2024 introduction of the two model families. (not read: fetch limit)
- [Recurrent Drafter for fast speculative decoding](https://arxiv.org/abs/2403.09919) — Apple's draft-model approach for speeding up generation. (not read: fetch limit)
- [Deploying Transformers on the Apple Neural Engine](https://machinelearning.apple.com/research/neural-engine-transformers) — How to adapt transformer layers for the iPhone's Neural Engine. (not read: fetch limit)
- [Textbooks Are All You Need (Phi-1)](https://arxiv.org/abs/2306.11644) — Shows a 1.3B coding model trained on curated and synthetic textbook-style data rivals much larger models. (not read: fetch limit)
- [Phi-4 Technical Report](https://arxiv.org/abs/2412.08905) — Microsoft's 14B model that leans on synthetic data for strong math reasoning. (not read: fetch limit)
- [Phi-4-mini-instruct model card](https://huggingface.co/microsoft/Phi-4-mini-instruct) — Model card for the smaller Phi-4 variant tuned for consumer GPUs. (not read: fetch limit)
- [Running Phi-4 locally with Microsoft Foundry Local](https://techcommunity.microsoft.com/blog/educatordeveloperblog/-/4466304) — Step-by-step guide to running Phi-4 on a local machine. (not read: fetch limit)
- [Gemma 2: Improving Open Language Models at a Practical Size](https://arxiv.org/abs/2408.00118) — Gemma 2 tech report: interleaved sliding-window/global attention and distillation for the 9B model. (not read: fetch limit)
- [Lightweight, multimodal, multilingual Gemma 3 models are streamlined for performance](https://developer.nvidia.com/blog/lightweight-multimodal-multilingual-gemma-3-models-are-streamlined-for-performance) — NVIDIA on running Gemma 3 variants, including on Jetson Orin edge devices. (not read: fetch limit)
- [GQA: Training generalized multi-query transformer models](https://arxiv.org/abs/2305.13245) — The grouped-query attention paper. (not read: fetch limit)
- [Fast Transformer Decoding: One Write-Head is All You Need](https://arxiv.org/abs/1911.02150) — Multi-query attention, the precursor to GQA. (not read: fetch limit)
- [Training Compute-Optimal Large Language Models (Chinchilla)](https://arxiv.org/abs/2203.15556) — DeepMind's scaling result of roughly 20 training tokens per parameter. (not read: fetch limit)
- [Chinchilla Scaling: A replication attempt](https://arxiv.org/abs/2404.10102) — Re-examines the Chinchilla fits. (not read: fetch limit)
- [Reconciling Kaplan and Chinchilla scaling laws](https://arxiv.org/abs/2406.12907) — Explains why the two scaling studies reached different optima. (not read: fetch limit)
- [Attention Is All You Need](https://arxiv.org/abs/1706.03762) — The original transformer paper. (not read: fetch limit)
- [Distilling the Knowledge in a Neural Network](https://arxiv.org/abs/1503.02531) — Hinton et al.'s knowledge distillation paper. (not read: fetch limit)

## Packages and tools

- [Foundry Local](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/) — Microsoft runtime for running models like Phi-4 on-device. · area: ai-llm
- [Greptile](https://www.greptile.com/) — Sponsor: AI PR review that runs changes in a sandbox (TREX) and has a CLI. · area: ai-llm
- [Tricentis AI Workspace](https://www.tricentis.com/) — Sponsor: orchestrates AI quality/testing agents across the SDLC. · area: testing

## Worth learning next

- KV cache sizing and grouped-query attention, to estimate memory for self-hosted inference.
- Building a small-model router with fallback to a large model in a Node.js API (latency and cost budgets).
- Speculative decoding and how inference servers like vLLM use it.

## Source

- Issue on the web: https://blog.bytebytego.com/p/large-language-models-vs-small-language
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19efa48ec58c0c33)
