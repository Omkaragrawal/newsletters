---
title: "The KV cache is now 890 bytes per token"
source: "LLMs Research"
date: 2026-11-21
topic: ml-fundamentals
tags: [kv-cache, llm-inference, quantization, transformers, deepseek]
link: "https://llmsresearch.substack.com/p/the-kv-cache-is-now-890-bytes-per"
gmail_thread: "1a1fea8c8a107b06"
---

## Summary

Breaks down how DeepSeek V4.1-Flash cut its global KV cache to about 890 bytes per token (437x smaller than its 2023 dense model), so a million-token context fits in under 1 GB of GPU memory. Most of the saving is architectural: the upper half of the network projects its keys/values from a single midpoint hidden state, and only four layers write cache at all. It also covers trained-in FP4 caches and what this means for teams serving agents.

## Key takeaways

- KV cache bytes per token = layers x KV heads x head dim x 2 x bytes per value; it decides how many long-context users a GPU can serve.
- Causal Encoder-Decoder: layers 21-40 build global keys/values from layer 20's output, so prompts only run through the bottom half during prefill (roughly halving prefill compute).
- Cross-layer sharing: of 38 global-attention layers, 4 "Full" layers write cache; others reuse the cache and/or the top-512 selected indices.
- The main cache is FP4 (E2M1) with one scale per 16 channels, trained in with quantization-aware training; the sliding-window cache stays FP8.
- Bounded replay of the last 128 tokens makes prefix-cache hits slightly non-deterministic; expect small drift between cache-hit and cache-miss outputs.
- For agent workloads, the harness alone moved one benchmark score by about 9 points, and medium-high reasoning effort recovers most accuracy at under half the tokens of max.

## Links

- [DeepSeek-V4.1-Flash: Pushing the Limits of KV Cache Compression](https://arxiv.org/abs/2609.19969) — DeepSeek's September 2026 paper on a 552B-parameter MoE model with a 1M-token context that reuses KV cache across layers and stores it in FP4, bringing the HBM-resident cache down to 890 bytes per token, about a quarter of V4-Flash.
- [TurboAngle: Near-Lossless KV Cache Compression via Uniform Angle Quantization](https://arxiv.org/abs/2603.27467) — The newsletter authors' own March 2026 paper: quantizes KV entries as angles after a fast Walsh-Hadamard rotation, with separate key and value codebooks and extra precision for sensitive early layers, reaching near-lossless quality on seven 1B-7B models at roughly 3.3-3.7 bits per element.
- [You Only Cache Once: Decoder-Decoder Architectures for Language Models](https://arxiv.org/abs/2405.05254) — Microsoft's YOCO design: a self-decoder builds a single global KV cache that a cross-decoder reuses, cutting memory and letting prefill stop halfway while staying competitive with standard transformers up to 1M tokens. DeepSeek credits it for its Causal Encoder-Decoder split.
- [Reducing Transformer Key-Value Cache Size with Cross-Layer Attention](https://arxiv.org/abs/2405.12981) — Proposes Cross-Layer Attention, where neighbouring layers share key/value heads on top of multi-query attention; at 1B and 3B scale it halves the KV cache again with accuracy close to MQA.

## Packages and tools

- [vLLM](https://github.com/vllm-project/vllm) — Open-source LLM inference and serving engine; the issue watches whether it adds a dedicated path for KV caches trained in FP4. · area: ai-llm
- [SGLang](https://github.com/sgl-project/sglang) — Fast serving framework for LLMs; named alongside vLLM as a candidate for native FP4-cache support. · area: ai-llm
- [OpenCode](https://github.com/sst/opencode) — Open-source terminal coding agent; one of the harnesses DeepSeek used (65.5% on DeepSWE v1.1). · area: ai-llm
- [Claude Code](https://www.npmjs.com/package/@anthropic-ai/claude-code) — Anthropic's agentic coding CLI; the same DeepSeek checkpoint scored 69.8% on DeepSWE v1.1 under it. · area: ai-llm
- [mini-SWE-agent](https://github.com/SWE-agent/mini-swe-agent) — Minimal software-engineering agent harness; gave the DeepSeek checkpoint its best DeepSWE v1.1 score (74.2%). · area: ai-llm

## Worth learning next

- KV cache math and prompt caching economics when building LLM features.
- Grouped-query attention, multi-head latent attention and sparse attention basics.

## Source

- Issue on the web: https://llmsresearch.substack.com/p/the-kv-cache-is-now-890-bytes-per
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a1fea8c8a107b06)
