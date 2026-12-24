---
title: "Paged Attention in LLMs"
source: "Daily Dose of Data Science"
date: 2026-03-10
topic: ai-engineering
tags: [kv-cache, inference-serving, vllm, gpu-memory, llm-inference]
link: "https://blog.dailydoseofds.com/p/paged-attention-in-llms"
gmail_thread: "19cd991f6c52bceb"
---

## Summary

A visual explainer of why LLM serving runs out of GPU memory before compute, and how Paged Attention fixes it. The KV cache stores keys and values of earlier tokens so each new token needs O(n) rather than O(n²) work, but classic implementations reserve one large contiguous block per request for the maximum length. Paged Attention borrows virtual memory paging from operating systems: small fixed-size blocks, a per-request block table, and shared blocks for common prefixes. It is the core of vLLM, and TensorRT-LLM and SGLang use similar schemes.

## Key takeaways

- Pre-allocating for the maximum length wastes most memory: reserving 2,048 tokens when responses average 200 is 10x over-reservation, and the original paper measured only 20-38% of KV cache memory actually used.
- Paged Attention splits the KV cache into fixed blocks (typically 16 tokens) that can sit anywhere in GPU memory; a block table maps logical block index to physical block, like an OS page table.
- Requests sharing a system prompt point their block tables at the same physical blocks and only get new blocks when their outputs diverge, which saves a lot in production where nearly every request shares a prompt.
- Reported gains are 2-4x higher throughput at the same latency, near-zero waste and larger batches on the same hardware.
- Practical lesson for app builders: keep a stable shared prefix (system prompt, tools) at the front of every request so prefix sharing and caching can kick in.

## Links

- [Efficient Memory Management for Large Language Model Serving with PagedAttention](https://arxiv.org/abs/2309.06180) — The original vLLM paper the issue cites for the 20-38% utilisation and 2-4x throughput numbers. (not read: fetch limit)

## Packages and tools

- [vLLM](https://github.com/vllm-project/vllm) — High-throughput LLM inference engine built around Paged Attention. · area: ai-llm
- [TensorRT-LLM](https://github.com/NVIDIA/TensorRT-LLM) — NVIDIA's inference library, which uses a similar paged KV cache. · area: ai-llm
- [SGLang](https://github.com/sgl-project/sglang) — Fast serving framework for LLMs with paged and prefix-shared KV caching. · area: ai-llm

## Worth learning next

- Prefix caching and prompt layout: how ordering system prompt, tools and user input affects cache hits and cost.
- Continuous batching in vLLM and how it interacts with paged KV memory.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/paged-attention-in-llms
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19cd991f6c52bceb)
