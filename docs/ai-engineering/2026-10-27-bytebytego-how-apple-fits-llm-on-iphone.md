---
title: "How Apple Fits an LLM on Your iPhone"
source: "ByteByteGo"
date: 2026-10-27
topic: ai-engineering
tags: [quantization, kv-cache, lora, llm-inference, mixture-of-experts]
link: "https://blog.bytebytego.com/p/how-apple-fits-an-llm-on-your-iphone"
gmail_thread: "1a17e03bd247a841"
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

## Links

- [Core ML Tools: palettization overview](https://apple.github.io/coremltools/docs-guides/source/opt-palettization-overview.html) — Apple's coremltools guide (credited as the source of several figures) on compressing a model by clustering its weights around centroids kept in a lookup table and storing each weight as an index into it. It also covers per-group lookup tables, per-channel scales, vector clustering and 8-bit tables that need iOS 18 or macOS 15.
- [Introducing Apple's On-Device and Server Foundation Models](https://machinelearning.apple.com/research/introducing-apple-foundation-models) — Apple's first write-up of its roughly 3B-parameter on-device model and larger server model. It covers low-bit compression averaging about 3.7 bits per weight, task-specific LoRA adapters and shared embedding tables, giving about 0.6 ms per prompt token to first token and around 30 tokens per second on an iPhone 15 Pro.
- [Updates to Apple's On-Device and Server Foundation Language Models](https://machinelearning.apple.com/research/apple-foundation-models-2025-updates) — Apple's 2025 follow-up on both models. It describes sharing the KV cache across model blocks to save memory, 2-bit compression of the on-device model, a parallel-track mixture-of-experts server model and the Foundation Models framework that lets developers call the on-device model.
- [Private Cloud Compute: A new frontier for AI privacy in the cloud](https://security.apple.com/blog/private-cloud-compute/) — Apple Security Research's description of PCC: user data is used only for the request, deleted afterwards and hidden even from Apple staff. The guarantees rest on Apple silicon, secure boot and code signing, a locked-down OS with no remote shell or general logging, and published software images that devices verify before sending data.

## Packages and tools

- [coremltools](https://github.com/apple/coremltools) — Apple's Python toolkit for converting and compressing models for Core ML, including the palettization and quantization behind the on-device model. · area: ai-llm
- [LoRA](https://github.com/microsoft/LoRA) — Low-rank adaptation; rank-16 adapters of tens of MB let summarisation, rewriting and extraction share one frozen base model. · area: ai-llm

## Worth learning next

- Quantization formats for self-hosted models (GGUF/INT4/INT8) and their quality trade-offs.
- LoRA adapter hot-swapping on one base model in vLLM for multi-feature serving.

## Source

- Issue on the web: https://blog.bytebytego.com/p/how-apple-fits-an-llm-on-your-iphone
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a17e03bd247a841)
