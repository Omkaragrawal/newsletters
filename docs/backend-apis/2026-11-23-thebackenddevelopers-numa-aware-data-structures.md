---
title: "NUMA-Aware Data Structures: The Cache Line That Saves Your Multi-Core Latency"
source: "The Backend Developers"
date: 2026-11-23
topic: backend-apis
tags: [performance, numa, concurrency, linux, latency]
link: "https://thebackenddevelopers.substack.com/p/numa-aware-data-structures-the-cache"
---

## Summary

Explains why adding cores or moving to a big multi-socket server can leave latency-sensitive workloads no faster: NUMA memory topology and false sharing on 64-byte cache lines. It presents three levers that must be used together (data layout, memory allocation policy and thread placement) and the standard Linux tools and libraries for each.

## Key takeaways

- On NUMA machines, memory access cost depends on which socket the core sits on; remote access is roughly 1.5x the latency of local, and many-core single-socket chips behave like multiple NUMA nodes.
- False sharing: independent variables on the same cache line force coherence traffic on every write, serialising threads that share no logical state; fix with padding, 64-byte alignment or per-thread sharding.
- First-touch allocation: the node that first writes a page owns it, so initialise data on the threads (and cores) that will use it.
- Pin threads (`taskset`, `sched_setaffinity`, cgroup cpusets) and bind memory together (`numactl --cpunodebind=0 --membind=0`, or `--interleave=all` for spread workloads); pinning without memory binding is pointless.
- Tools: libnuma, jemalloc/tcmalloc/mimalloc NUMA-aware allocation, LMAX Disruptor for false-sharing-free ring buffers, and the Kubernetes Topology Manager for NUMA-aligned pods.

## Worth learning next

- Node.js worker_threads and cluster on large hosts: process-per-core with pinning versus threads.
- Kubernetes Topology Manager and CPU Manager static policy for latency-sensitive pods.
