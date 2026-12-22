---
title: "Quantization & Pruning — Optimizing Models for Edge Deployment"
source: "System Design Roadmap"
date: 2026-09-25
topic: ml-fundamentals
tags: [quantization, pruning, edge-computing, llm-inference]
link: "https://systemdr.systemdrd.com/p/quantization-and-pruning-optimizing"
gmail_thread: "1a0d7b23ea5ce01e"
---

## Summary

A lesson in the AI and LLM infrastructure section of System Design Roadmap explaining the two main ways to shrink a model for on-device use. Quantization lowers the numeric precision of weights and activations; pruning removes parameters. It explains why structured pruning is what actually speeds up standard hardware and which order to apply the two in. Free preview only: the email stops after the opening sections.

## Key takeaways

- Memory math drives edge deployment: a 7B model needs about 28 GB at FP32 but about 3.5 GB at 4-bit, which is what makes it fit on a phone with room for the KV cache.
- Quantization keeps every parameter but stores it coarsely (value ≈ scale × int); pruning deletes parameters.
- Unstructured pruning (zeroing small weights) rarely speeds up inference without sparse-kernel support such as NVIDIA's 2:4 sparsity; structured pruning (removing channels, heads or layers) gives real latency wins on ordinary hardware.
- Typical pipeline: structured prune (30-40% fewer parameters), fine-tune to recover accuracy, then quantize to INT8/INT4; quantizing first makes pruning decisions noisier.

## Links

- [Quantization & Pruning — Optimizing Models for Edge Deployment](https://systemdr.systemdrd.com/p/quantization-and-pruning-optimizing) — The lesson itself (paywalled after the introduction).

## Worth learning next

- GGUF/llama.cpp quantization levels and their quality trade-offs when running local models.
- How quantization interacts with KV-cache size and batch throughput in an inference server.

## Source

- Issue on the web: https://systemdr.systemdrd.com/p/quantization-and-pruning-optimizing
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0d7b23ea5ce01e)
