---
title: "The Secret Architecture Behind AI Data Centers"
source: "System Design One (Neo Kim)"
date: 2026-06-19
topic: cloud-aws
tags: [ai-infrastructure, data-centers, gpus, networking, distributed-training, storage]
link: "https://newsletter.systemdesign.one/p/what-is-ai-infrastructure"
gmail_thread: "19edf27409ff13a3"
---

## Summary

A guest post by AI-infrastructure educator Ashish Prajapati (issue #155) arguing that AI progress is driven as much by infrastructure as by models. It frames an AI data center as a factory (data as raw material, GPUs as machines, network as transport, storage as warehouse) and walks through the layers: physical limits of power, cooling and floor space; why GPUs and DPUs sit beside CPUs; the memory and storage hierarchy that keeps GPUs fed; and the network fabrics that let thousands of GPUs train together. The free version stops after the networking section; the parts on splitting work across GPUs and orchestration are for paid members.

## Key takeaways

- A single GPU rack can draw 80 to 120 kW (roughly 40 homes at full load), so facility power, cooling and space cap AI scale before software does; liquid cold-plate cooling is replacing air to allow denser racks.
- GPUs are usually starved for data rather than short of compute: HBM (tens of GB) is fast but tiny, then CPU RAM, NVMe and object storage each trade speed for capacity, and an idle GPU costs as much as a busy one.
- Training storage is tiered: hot NVMe for active data and checkpoints, warm parallel file systems (Lustre, GPFS) for shared access, cold object storage (S3) for raw data and old checkpoints.
- Inside a server GPUs talk over NVLink; between servers over InfiniBand or RoCE in a leaf-spine topology where any two servers are at most two hops apart; general Ethernet is not built for AI's bandwidth and latency needs.
- Amdahl's law applies: adding GPUs adds synchronisation overhead, so past some point the bottleneck moves from compute to communication.
- RDMA, kernel bypass, GPUDirect and zero-copy pipelines shorten the data path so the cluster behaves more like one processor; DPUs offload networking, storage I/O and security from CPUs and GPUs.

## Links

- [Become a Solutions Architect (BeSA)](https://besaprogram.com/) — The author's free mentoring programme for engineers moving into solutions-architect roles. (not read: fetch limit)

## Packages and tools

- [Lustre](https://www.lustre.org/) — Parallel distributed file system used as the warm storage tier in AI clusters. · area: devops-infra
- [Amazon S3](https://aws.amazon.com/s3/) — Object storage used as the cold tier for raw datasets and older checkpoints. · area: devops-infra

## Worth learning next

- RDMA and RoCE basics, and how they differ from TCP networking used by typical backend services.
- Storage tiering and checkpointing strategies on AWS (FSx for Lustre plus S3).
- Amdahl's law applied to scaling any distributed service, not just GPU clusters.

## Source

- Issue on the web: https://newsletter.systemdesign.one/p/what-is-ai-infrastructure
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19edf27409ff13a3)
