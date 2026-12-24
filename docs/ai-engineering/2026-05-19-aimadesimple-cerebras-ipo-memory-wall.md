---
title: "Cerebras: The $56.4 Billion IPO Challenging NVIDIA's Memory Wall"
source: "Artificial Intelligence Made Simple"
date: 2026-05-19
topic: ai-engineering
tags: [ai-hardware, inference, memory-bandwidth, gpus, ai-economics]
link: "https://www.artificialintelligencemadesimple.com/p/cerebras-the-564-billion-ipo-challenging"
gmail_thread: "19e3d0f839b92bbe"
---

## Summary

A long deep dive on Cerebras, timed with its IPO, built around one claim: LLM decode is limited by memory bandwidth, not compute. It explains the roofline problem on GPUs, why forty years of wafer-scale attempts failed (Trilogy, ETA, Anamartic, Tesla Dojo), and how Cerebras solved the five physical blockers (reticle limit, defects, power delivery, cooling, thermal expansion). It then does the bandwidth maths, explains how inference runs across several wafers, and weighs the downsides: tiny SRAM capacity, a thin software ecosystem, per-wafer compilation, reliability unknowns, revenue concentration and a loss-making OpenAI contract.

## Key takeaways

- Decode needs about 1 FLOP per byte of weights read, while an H100 only stays busy above about 295 FLOPs per byte, so decode runs at well under 1% of peak; more compute doesn't help, only more bandwidth does.
- Bytes per FLOP is the fair comparison: WSE-3 delivers about 0.168 (21 PB/s aggregate over 125 PFLOPS) vs about 0.0034 for an H100, roughly 50x, which matches observed Llama 3 70B single-stream speeds of about 2,100 tokens/s vs 30-50 on one H100.
- The catch is capacity: 44 GB of SRAM per wafer means a 70B FP16 model (about 140 GB) needs four CS-3 systems ($8-12M) where one 141 GB HBM GPU card would hold it; DeepSeek-R1 at full precision would need about 30 systems.
- Batching economics flip: GPUs need large batches to amortise each HBM weight read, while Cerebras runs fast at batch 1 but must interleave 4-10 users through a multi-wafer pipeline to avoid 75% idle silicon.
- Time to first token is the hidden weakness: about 1.53 s prefill on gpt-oss-120B adds up across a 30-call agent loop, where a GPU cluster with faster prefill can match total time.
- Each wafer has a unique dead-core map (about 70,000 disabled cores), so binaries are not portable, custom operators can take 3+ hours to compile, and vLLM, FlashAttention, Triton and CUTLASS don't run on it.
- Business risk: 86% of 2025 revenue came from two Abu Dhabi entities, the OpenAI capacity deal prices out at roughly -81% gross margin per system before reselling idle time, and there is no committed long-term TSMC wafer allocation.

## Links

- [The post itself](https://www.artificialintelligencemadesimple.com/p/cerebras-the-564-billion-ipo-challenging) — The full deep dive summarised above. (not read: fetch limit)
- The post also points to the author's earlier pieces on what a token costs, Liquid AI and edge models, AI inference as its own category, and the memory wall, plus explainers on IR drop and Hugging Face model coverage; these were only tracking links in the email.

## Packages and tools

- [vLLM](https://github.com/vllm-project/vllm) — Open-source LLM serving engine; named as one of the GPU tools that does not run on Cerebras. · area: ai-llm
- [FlashAttention](https://github.com/Dao-AILab/flash-attention) — Fast attention kernels for GPUs, missing on Cerebras. · area: ai-llm
- [Triton](https://github.com/triton-lang/triton) — Language and compiler for writing GPU kernels. · area: ai-llm
- [CUTLASS](https://github.com/NVIDIA/cutlass) — NVIDIA's CUDA templates for fast matrix maths. · area: ai-llm

## Worth learning next

- Roofline models and arithmetic intensity: how to tell if a workload is compute-bound or memory-bound.
- Prefill vs decode in LLM serving, and why TTFT matters more for agent loops than tokens per second.
- KV cache sizing and batching strategies (continuous batching) on GPU inference servers.

## Source

- Issue on the web: https://www.artificialintelligencemadesimple.com/p/cerebras-the-564-billion-ipo-challenging
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19e3d0f839b92bbe)
