---
title: "CXL: The Interconnect Reshaping Server Memory for Modern Backends"
source: "The Backend Developers"
date: 2026-10-23
topic: architecture
tags: [numa, linux, kv-cache, memory-bandwidth, ai-infrastructure]
link: "https://thebackenddevelopers.substack.com/p/cxl-the-interconnect-reshaping-server"
---

## Summary

The issue argues that memory capacity, not compute, is now the main bottleneck for AI inference, in-memory databases and large data pipelines, and that Compute Express Link (CXL) is the hardware answer. CXL runs three protocols (CXL.io, CXL.cache and CXL.mem) over the physical PCIe link, so a CPU can load and store to device-attached memory coherently instead of copying data with DMA. CXL memory has roughly 2-4x the latency of local DDR5 but close to the same bandwidth, which makes it a "warm data" tier between DRAM and NVMe. The author notes that no major cloud provider runs it in production yet and that software support stops at the Linux kernel's NUMA layer.

## Key takeaways

- CXL.io handles discovery and configuration, CXL.cache lets devices cache host memory coherently, and CXL.mem lets the host map device memory as ordinary RAM.
- Reported figures: about 170-400 ns access latency against roughly 80-100 ns for local DDR5, with over 50 GB/s per device (near DDR5 bandwidth) and 10-100x faster than NVMe.
- Keep the hottest, latency-sensitive data in local DRAM; use CXL for data too big for DRAM but too frequently read for SSDs.
- LLM KV cache offload is the main driver: it needs capacity and bandwidth more than the lowest latency.
- The near-term win is pooling and tiering "stranded" memory across a fleet (claimed 3-7x density and up to 25% cost reduction); multi-host sharing from CXL 3.0 is not yet in production.
- Linux 6.x exposes CXL memory as a CPU-less NUMA node, so today you place memory with numactl --membind, libnuma or DAX mmap; there are no high-level language libraries yet.

## Worth learning next

- NUMA topology and memory placement on Linux (numactl, memory policies) for large Node.js or JVM services
- KV cache offloading strategies in LLM inference servers such as vLLM
- Memory tiering in Kubernetes node design and how pods could be scheduled onto memory-rich nodes
