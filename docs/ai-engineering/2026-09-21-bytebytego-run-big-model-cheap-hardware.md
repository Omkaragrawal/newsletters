---
title: "How to Run a Big Model on Cheap Hardware?"
source: "ByteByteGo"
date: 2026-09-21
topic: ai-engineering
tags: [local-llm, quantization, kv-cache, inference, speculative-decoding, mixture-of-experts]
link: "https://blog.bytebytego.com/p/how-to-run-a-big-model-on-cheap-hardware"
gmail_thread: "1a0c49d6f08bb863"
---

## Summary

An explainer on why a downloaded model may not run on a desktop and how to make it fit. It covers what inference needs (weights in memory, compute, memory bandwidth, prefill vs decode), why local execution can be worth it, and the main techniques: quantization, layer-wise offloading, mixture of experts, distillation, pruning, KV cache control, better runtimes (FlashAttention, PagedAttention, batching) and speculative decoding. It closes with a worked example for a machine with 32 GB RAM and 8 GB VRAM. Sponsor slots are left out.

## Key takeaways

- Raw weight memory is parameters x bytes per weight: an 8B model needs about 16 GB at 16-bit and about 4 GB at 4-bit, before runtime overhead and the KV cache.
- RAM and discrete-GPU VRAM are separate pools (32 GB + 8 GB is not 40 GB of fast memory), and for single-user generation memory bandwidth, not FLOPs, is usually the limit.
- Lower precision does not guarantee proportional speed: some runtimes store 4-bit weights but compute at higher precision; always evaluate quality on your own tasks after quantizing.
- Offloading trades memory for time: moving 10 GB of weights per step over a 10 GB/s link costs about one second per token, fine for batch jobs but not an interactive assistant.
- MoE cuts compute per token (active parameters) but not storage (total parameters): a 40B MoE at 4-bit still needs about 20 GB.
- Long prompts can OOM even when the weights fit, because the KV cache grows with sequence length and with concurrent conversations; retrieve relevant passages, trim history, or quantize/offload the cache.
- Measure answer quality, peak memory, time to first token and tokens per second; the savings from each technique do not simply multiply.

## Links

- [How to Run a Big Model on Cheap Hardware?](https://blog.bytebytego.com/p/how-to-run-a-big-model-on-cheap-hardware) — The article itself, with diagrams for each technique (not read: from issue text).

## Packages and tools

- [vLLM](https://github.com/vllm-project/vllm) — Inference server that introduced PagedAttention to manage the KV cache in blocks · area: ai-llm
- [FlashAttention](https://github.com/Dao-AILab/flash-attention) — Exact attention computed in blocks to cut GPU memory traffic · area: ai-llm

## Worth learning next

- Run a 4-bit 8B model locally (for example with llama.cpp or Ollama) and measure time to first token and tokens per second at several context lengths.
- KV cache sizing for concurrent requests when self-hosting a model behind a Node.js API.

## Source

- Issue on the web: https://blog.bytebytego.com/p/how-to-run-a-big-model-on-cheap-hardware
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0c49d6f08bb863)
