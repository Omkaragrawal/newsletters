---
title: "How LLM Inference Works at Scale"
source: "System Design One"
date: 2026-12-08
topic: ai-engineering
tags: [llm-inference, vllm, model-parallelism, mixture-of-experts, gpu]
link: "https://newsletter.systemdesign.one/p/how-llm-inference-works-at-scale"
---

## Summary

A primer on inference engines and on how models are spread across GPUs. It compares vLLM, TensorRT-LLM, TGI, SGLang and llama.cpp, then explains tensor, pipeline and expert parallelism and how mixture-of-experts models change memory and routing concerns. The emailed version is a teaser; the autoscaling section is subscriber-only.

## Key takeaways

- vLLM uses PagedAttention (fixed-size KV-cache blocks) to cut wasted GPU memory; SGLang's RadixAttention reuses work for shared prompt prefixes; TGI is in maintenance mode, with vLLM or SGLang recommended instead.
- A 70B model at 2 bytes per parameter needs about 140 GB for weights alone, more than one 80 GB GPU: split the model for capacity, replicate it for throughput.
- Tensor parallelism splits work inside a layer and needs fast links (NVLink); pipeline parallelism assigns layer groups to GPUs and suffers from pipeline bubbles.
- MoE models activate only a few experts per token (Mixtral about 13B active of 47B; DeepSeek-V3 37B of 671B), but all weights must still be stored.
- With expert parallelism, router hot spots queue tokens on one GPU while others idle, so load balancing matters.

## Worth learning next

- Prefix caching and how to structure prompts (stable system prompt first) to benefit from it.
- Capacity planning for self-hosted inference: KV-cache memory per request and continuous batching.
