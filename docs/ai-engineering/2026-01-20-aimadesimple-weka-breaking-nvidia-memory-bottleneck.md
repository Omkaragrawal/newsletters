---
title: "How One Startup is Breaking Nvidia's Memory Bottleneck"
source: "Artificial Intelligence Made Simple"
date: 2026-01-20
topic: ai-engineering
tags: [kv-cache, inference, ai-infrastructure, storage, rdma, gpu]
link: "https://www.artificialintelligencemadesimple.com/p/how-one-startup-is-breaking-nvidias"
gmail_thread: "19bd8f432fd45b57"
---

## Summary

A long deep dive into WEKA and the claim that memory, not compute, is the next bottleneck for agentic and long-context AI. When a session's KV cache is evicted from GPU memory (HBM) or the request lands on another server, the model must redo the whole prefill, a "recompute tax". WEKA's answer is NeuralMesh, a kernel-bypass, RDMA-based distributed storage data plane with hashed metadata, and Augmented Memory Grid (AMG), which uses GPUDirect Storage to treat pooled NVMe as an extra KV-cache tier. The article walks through I/O-path overheads, the G1-G4 memory tiers, failure modes, the competitive landscape and ROI scenarios for neoclouds, vertical SaaS, agent platforms and model labs.

## Key takeaways

- Inference has two phases with different limits: prefill (compute-heavy, processes the whole prompt) and decode (one token at a time, memory-bound); losing the KV cache between turns forces a full prefill again.
- Llama 70B's KV cache at 128k tokens is about 20 GB (2 x 80 layers x 64 heads x 128 dim x 128,000 tokens x 2 bytes), so a few long sessions exhaust an 80 GB GPU.
- Cost tiers: HBM about $100/GB (80 GB, volatile, ~3 TB/s), DRAM ~100 GB/s, networked NVMe about $0.20/GB at petabyte scale; AMG reaches 40-340 GB/s, close enough to DRAM that fetching cached state beats recomputing it (19.7x faster in the article's test).
- Inconsistency to note: the recompute-waste formula uses a 400-second prefill to reach $6.67/hour ($4,800/month) per GPU, while the same section quotes a 39.4-second prefill for 128k tokens (~$0.03 per request); with 39.4 s the waste would be about ten times lower.
- Kernel bypass is the main lever: a user-space RTOS on pinned cores, DPDK networking, polling instead of interrupts and zero-copy paths cut I/O latency from 100+ µs to the low tens or single digits and remove jitter; RDMA lets NICs move data without the CPU.
- Central metadata servers become the bottleneck when 1,000 nodes open files at once; WEKA spreads metadata by consistent hashing and reports IO500 metadata of 1,753 vs 895 kIOP/s for Lustre.
- Vendor-reported results: CoreWeave saw up to 4.2x more tokens per GPU and up to 6x lower time-to-first-token once DRAM cache filled; WEKA measured 41x lower TTFT on 105k-token inputs (23.97 s to 0.58 s); Stability AI reported 93% GPU utilisation and 35% shorter training.
- Gains depend entirely on cache hit rate: random single-turn traffic gets nothing; multi-turn, agentic and coding workloads that reuse context benefit. Limits include fabric congestion (incast) and an "eviction cliff" when the working set outgrows the NVMe tier.
- Externalised KV cache removes session pinning, so GPUs become stateless workers that can serve any request, which fixes fragmentation and helps failover and autoscaling.

## Links

These references are linked in the email only through tracking redirects, so they are listed by title.

- NVIDIA and WEKA memory tiers for AI factories (G1 HBM, G2 system RAM, G3 local SSD, G4 shared storage) — The tier terminology the article adopts. (not read: fetch limit)
- WEKA NeuralMesh whitepaper — Design goals: all-flash performance, NAS features and cloud-style scaling in one system. (not read: fetch limit)
- DPDK (Data Plane Development Kit) — The user-space packet-processing framework used for kernel-bypass networking. (not read: fetch limit)
- Stability AI case study — Source of the 93% GPU utilisation and 35% faster training figures. (not read: fetch limit)
- RDMA explainer — Background on remote direct memory access. (not read: fetch limit)
- IO500 benchmark results — Source of the WEKA versus Lustre metadata numbers. (not read: fetch limit)
- [Agents at Scale: Escaping Upside-Down Tokenomics with up to 4.2x Efficiency](https://weka.io/article/agents-at-scale-escaping-upside-down-tokenomics-with-up-to-4-2x-efficiency) — WEKA's write-up of the CoreWeave AMG results the article relies on. (not read: fetch limit)

## Packages and tools

- [WEKA NeuralMesh and Augmented Memory Grid](https://www.weka.io/product/augmented-memory-grid/) — Distributed NVMe data plane plus a KV-cache tier for GPUs. · area: devops-infra
- [DPDK](https://github.com/DPDK/dpdk) — Kernel-bypass packet processing libraries. · area: http-networking
- [NVIDIA GPUDirect Storage](https://developer.nvidia.com/gpudirect-storage) — DMA from NVMe or network storage straight into GPU memory. · area: devops-infra
- [Lustre](https://www.lustre.org/) — Parallel filesystem used as the comparison baseline. · area: devops-infra

## Worth learning next

- KV-cache offloading in open serving stacks (vLLM with LMCache, NVIDIA Dynamo) and how prefix caching changes cost per session.
- Kernel bypass and io_uring: what polling and zero-copy buy over the normal Linux I/O path.
- Consistent hashing for metadata placement, as used here and in Dynamo-style stores.

## Source

- Issue on the web: https://www.artificialintelligencemadesimple.com/p/how-one-startup-is-breaking-nvidias
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19bd8f432fd45b57)
