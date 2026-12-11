---
title: "The KV cache is now 890 bytes per token"
source: "LLMs Research"
date: 2026-11-21
topic: ml-fundamentals
tags: [kv-cache, llm-inference, quantization, transformers, deepseek]
link: "https://llmsresearch.substack.com/p/the-kv-cache-is-now-890-bytes-per"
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

## Worth learning next

- KV cache math and prompt caching economics when building LLM features.
- Grouped-query attention, multi-head latent attention and sparse attention basics.
