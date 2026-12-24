---
title: "CPU vs GPU vs TPU vs NPU vs LPU"
source: "Daily Dose of Data Science"
date: 2026-03-27
topic: ml-fundamentals
tags: [ai-hardware, gpu, tpu, inference, hardware]
link: "https://blog.dailydoseofds.com/p/cpu-vs-gpu-vs-tpu-vs-npu-vs-lpu"
gmail_thread: "19d2bbd9280a36c1"
---

## Summary

A visual comparison of the five processor designs that run AI today, each trading flexibility against parallelism and memory access. CPUs have a few strong cores and deep caches for branching, system and database work; GPUs run thousands of small cores in lockstep, which suits training; TPUs use a compiler-scheduled systolic grid of multiply-accumulate units; NPUs are low-power MAC arrays with on-chip SRAM for phones and wearables; and Groq's LPU keeps all weights in on-chip SRAM with fully deterministic scheduling. The post extends ByteByteGo's earlier CPU/GPU/TPU visual with NPU and LPU and points to its own CUDA programming walkthrough.

## Key takeaways

- The progression from CPU to LPU is a steady trade of generality for efficiency: each step hard-wires more of the matrix-multiply workload and removes more runtime scheduling.
- TPU systolic arrays pass weights in from one side and activations from the other, so partial sums flow between MAC units without a round trip to memory; scheduling is done by the compiler, not the hardware.
- NPUs (Apple Neural Engine, Intel NPU) swap high-bandwidth memory for low-power system memory to run inference within single-digit watts on edge devices.
- Groq's LPU takes off-chip memory out of the critical path entirely: no cache misses and predictable latency, but so little memory per chip that one large model needs hundreds of linked chips.
- CPUs stay the right tool for decision-heavy code (operating systems, databases, request handling); they are weak only at repetitive dense math like matrix multiplication.

## Links

- [Implementing (Massively) Parallelized CUDA Programs From Scratch Using CUDA Programming](https://www.dailydoseofds.com/implementing-massively-parallelized-cuda-programs-from-scratch-using-cuda-programming) — The newsletter's own hands-on guide to CUDA threads, blocks and grids, linked for readers who want to program GPUs directly; summary from the issue. (not read: fetch limit)
- [EP205: CPU vs GPU vs TPU (ByteByteGo note)](../backend-apis/2026-03-07-bytebytego-ep205-cpu-vs-gpu-vs-tpu.md) — The ByteByteGo visual this post says it builds on; already in this knowledge base.

## Packages and tools

- [CUDA](https://developer.nvidia.com/cuda-toolkit) — NVIDIA's GPU programming platform, recommended for hands-on GPU work. · area: ai-llm
- [Groq](https://groq.com/) — Maker of the LPU, an SRAM-only, compiler-scheduled inference chip. · area: ai-llm
- [Teleport Agentic Identity Framework](https://goteleport.com/) — Open-source architecture giving each AI agent its own cryptographic identity with runtime access checks, shadow-agent and MCP-server discovery, and LLM rate limits and budgets (sponsor). · area: security

## Worth learning next

- Why LLM inference is usually memory-bandwidth bound, and how that drives HBM, SRAM-only designs and batching.
- The roofline model for judging whether a workload is compute or memory bound.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/cpu-vs-gpu-vs-tpu-vs-npu-vs-lpu
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19d2bbd9280a36c1)
