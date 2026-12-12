---
title: "High Performance LLM Inference"
source: "System Design One"
date: 2026-11-09
topic: ai-engineering
tags: [inference, llm-serving, kv-cache, batching, prompt-caching]
link: "https://newsletter.systemdesign.one/p/how-to-optimize-llm-inference"
gmail_thread: "1a1bfe0bc74c5b03"
---

## Summary
The issue argues that faster LLM inference comes mostly from better scheduling and memory use rather than bigger GPUs. It walks through batching, continuous batching with iteration-level scheduling, prefix caching, request scheduling with admission control, PagedAttention and FlashAttention, explaining what problem each solves. The email is a teaser: the later sections on GPU kernels and beyond are for paid members, but the free part covers the core serving techniques in detail.

## Key takeaways
- Batching improves throughput by reusing model weights across many sequences per decode step, but each sequence still adds compute and KV-cache memory.
- Static batching wastes slots when short requests finish early; continuous batching swaps requests in and out between generation steps.
- Prefix caching reuses KV data only for an identical prompt beginning, so put stable content (system prompt, shared documents) first and variable parts last.
- Schedulers combine ordering (FCFS or priority) with admission control based on free KV-cache memory and token budgets.
- PagedAttention stores the KV cache in fixed-size blocks tracked by a block table, cutting fragmentation and enabling shared prefix blocks; vLLM reported 2-4x throughput gains.
- FlashAttention computes exact attention in tiles in on-chip SRAM, reducing slow HBM traffic; it does not remove the quadratic compute.

## Links

- [High Performance LLM Inference](https://newsletter.systemdesign.one/p/how-to-optimize-llm-inference) — The post itself, which has no outbound content links; the free part explains batching, continuous batching with iteration-level scheduling, prefix caching, request scheduling and admission control, PagedAttention and FlashAttention, and the GPU kernels section onward is for paid subscribers.

## Packages and tools

- [vLLM](https://github.com/vllm-project/vllm) — Open-source LLM serving engine that introduced PagedAttention and uses continuous batching; its paper reported near-zero KV-cache waste and 2 to 4 times higher throughput. · area: ai-llm
- [FlashAttention](https://github.com/Dao-AILab/flash-attention) — Exact attention kernels that tile the computation in on-chip SRAM to cut reads and writes to GPU HBM. · area: ai-llm

## Worth learning next
- Order prompts in your own LLM-backed Node.js services so the stable prefix is cacheable, and measure time-to-first-token before and after.
- Run vLLM in a Docker container and watch throughput change as you vary concurrent requests and max sequence length.

## Source

- Issue on the web: https://newsletter.systemdesign.one/p/how-to-optimize-llm-inference
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a1bfe0bc74c5b03)
