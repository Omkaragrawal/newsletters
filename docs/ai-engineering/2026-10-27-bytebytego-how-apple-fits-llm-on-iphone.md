---
title: "How Apple Fits an LLM on Your iPhone"
source: "ByteByteGo"
date: 2026-10-27
topic: ai-engineering
tags: [quantization, kv-cache, lora, llm-inference, mixture-of-experts]
link: "https://blog.bytebytego.com/p/how-apple-fits-an-llm-on-your-iphone"
---

## Summary

Walks through how Apple runs a ~3B-parameter foundation model on iPhones despite tight memory, memory bandwidth, battery and thermal limits. The answer is a stack of techniques: aggressive mixed-precision palettization of weights, cross-layer KV-cache sharing, LoRA adapters so features share one base model, careful hardware-specific layouts for the Neural Engine, and a routing decision that sends harder requests to Private Cloud Compute. It ends with Apple's 2026 sparse model that keeps experts on flash and loads only what a prompt needs.

## Key takeaways

- At 16-bit, 3B parameters need ~6 GB before activations, KV cache and the rest of the OS; memory bandwidth (fetching weights per token) is as much a bottleneck as capacity.
- Palettization: cluster similar weights, store a small lookup table, and have each weight hold a 2- or 4-bit index. An earlier model averaged 3.7 bits/weight (~1.39 GB); the later one uses 2-bit decoder weights and 4-bit embeddings, made viable by quantization-aware training.
- Spend more bits on sensitive components and fewer on tolerant ones; mixed precision beats uniform quantization at the same size.
- Cross-layer KV sharing: split the model into two blocks (5:3 depth ratio); the second block reuses the K/V from the first block's last layer, cutting KV-cache memory by 37.5%.
- Rank-16 LoRA adapters (tens of MB each) on attention, output projections and feed-forward layers let summarisation, rewriting and extraction share one frozen base and be hot-swapped.
- Hybrid routing: simple tasks stay on device; complex ones go to Private Cloud Compute, where requests are encrypted to attested nodes only. The 2026 sparse model (20B total, 1-4B active) keeps experts on flash and loads them into RAM per prompt.

## Worth learning next

- Quantization formats for self-hosted models (GGUF/INT4/INT8) and their quality trade-offs.
- LoRA adapter hot-swapping on one base model in vLLM for multi-feature serving.
