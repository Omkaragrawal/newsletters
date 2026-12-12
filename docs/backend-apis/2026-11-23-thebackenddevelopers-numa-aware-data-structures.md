---
title: "NUMA-Aware Data Structures: The Cache Line That Saves Your Multi-Core Latency"
source: "The Backend Developers"
date: 2026-11-23
topic: backend-apis
tags: [performance, numa, concurrency, linux, latency]
link: "https://thebackenddevelopers.substack.com/p/numa-aware-data-structures-the-cache"
gmail_thread: "1a20669aa393c79b"
---

## Summary

Explains why adding cores or moving to a big multi-socket server can leave latency-sensitive workloads no faster: NUMA memory topology and false sharing on 64-byte cache lines. It presents three levers that must be used together (data layout, memory allocation policy and thread placement) and the standard Linux tools and libraries for each.

## Key takeaways

- On NUMA machines, memory access cost depends on which socket the core sits on; remote access is roughly 1.5x the latency of local, and many-core single-socket chips behave like multiple NUMA nodes.
- False sharing: independent variables on the same cache line force coherence traffic on every write, serialising threads that share no logical state; fix with padding, 64-byte alignment or per-thread sharding.
- First-touch allocation: the node that first writes a page owns it, so initialise data on the threads (and cores) that will use it.
- Pin threads (`taskset`, `sched_setaffinity`, cgroup cpusets) and bind memory together (`numactl --cpunodebind=0 --membind=0`, or `--interleave=all` for spread workloads); pinning without memory binding is pointless.
- Tools: libnuma, jemalloc/tcmalloc/mimalloc NUMA-aware allocation, LMAX Disruptor for false-sharing-free ring buffers, and the Kubernetes Topology Manager for NUMA-aligned pods.

## Links

- [Non-uniform memory access](https://en.wikipedia.org/wiki/Non-uniform_memory_access) — Wikipedia's article on NUMA, where a processor reaches its own local memory faster than other sockets' memory, covering why it suits workloads with good data locality, its history from 1990s vendors to Opteron and Nehalem, OS support and cache-coherence overhead.
- [NUMA Explained: How Memory Topology Affects Server Performance in 2026](https://servermall.com/blog/numa-in-simple-terms-impact-on-performance/) — Servermall's plain-language explainer on how poor NUMA placement raises tail latency and hurts scaling for large VMs, databases and in-memory workloads, with advice to size VMs within one node, take care with BIOS NUMA settings and check per-node statistics.
- [NUMA (Non-uniform memory access) Architecture](https://medium.com/@lioie6478/numa-non-uniform-memory-access-architecture-9492b0f267e7) — A Medium explainer on NUMA memory domains, local versus remote access through interconnect components such as QPI and the Global Queue, and domain migration as a way to cut remote access at some extra cost.
- [NUMA Architecture: Non-Uniform Memory Access](https://kindatechnical.com/computer-architecture/numa-architecture-non-uniform-memory-access.html) — A tutorial showing how a parallel program slows down on a multi-socket server because of where its buffer was placed, explaining Linux's first-touch policy and fixes with per-worker first touch, numactl, libnuma and numastat.
- [NUMA, Memory Hierarchy, and Cache Locality](https://lowlatencyops.com/performance/numa-and-cache-locality/) — A low-latency messaging guide showing that cache and memory latency, from about 1 ns in L1 to about 70 ns in DRAM, plus NUMA placement dominate Aeron's tail latency, so threads should be pinned to the NIC's NUMA node with hot buffers kept in L3. It notes the cache domain differs by CPU: a chiplet with its own L3 slice on AMD EPYC, closer to one socket-wide cache on Intel Xeon and AWS Graviton.
- [NUMA, Multicore Performance, and Energy](https://jonghoon.blog/posts/numa-multicore-performance-energy/) — A blog post on NUMA effects on multicore performance and energy use. (summary from the article)
- [Understanding NUMA: memory locality in multi-socket servers](https://server-configurator.com/learn/understanding-numa-memory-locality-in-servers) — Explains why remote memory access on a multi-socket server adds latency and uses inter-socket bandwidth, traces poor locality to uneven DIMM population, oversized VMs and manual pinning, and recommends balanced memory and right-sized VMs.
- [NUMA Memory Performance](https://docs.kernel.org/admin-guide/mm/numaperf.html) — Linux kernel admin docs on how CPUs and memory ranges are ranked into access classes and how sysfs reports bandwidth, latency and memory-side cache attributes so software can choose where to allocate memory.
- [Reducing False Sharing Risks by Reorganizing Concurrent Code Data Structures](https://www.in-com.com/blog/reducing-false-sharing-risks-by-reorganizing-concurrent-code-data-structures/) — Explains how threads updating different variables on one cache line slow each other down and argues for fixing data layout, through isolated hot fields, padding and alignment, per-thread or per-NUMA-node sharding and lock-free designs, alongside a pitch for IN-COM's analysis tool.
- [Cache lines, false sharing and alignment](https://stackoverflow.com/questions/18236603/cache-lines-false-sharing-and-alignment) — A Stack Overflow question on aligning C++ data to avoid false sharing. (summary from the article)
- [False Sharing](https://docs.kernel.org/kernel-hacking/false-sharing.html) — Kernel docs explaining false sharing, where CPUs keep reloading a cache line because a frequently written field sits next to read-mostly data, such as a refcount beside a name. They list common causes, the perf-c2c and pahole tools for finding it, and fixes such as isolating hot fields or using per-CPU counters.
- [False Sharing and Structure Padding in C++](https://salivity.github.io/cpp/article/false-sharing-and-structure-padding-in-c) — Explains padding structs in C++ to keep hot fields on separate cache lines. (summary from the article)
- [cpp_tutorials: false_sharing_numa.md](https://github.com/behnamasadi/cpp_tutorials/blob/master/docs/system_design/false_sharing_numa.md) — A C++ tutorial on false sharing and how to spot it with perf c2c and fix it with padding and std::hardware_destructive_interference_size, plus NUMA remote-memory costs and fixes with numactl, libnuma, CPU affinity and NUMA-sharded data structures.
- [NUMA Memory Access and False Sharing](https://www.mysimulator.uk/articles/numa-false-sharing/) — Explains how MESI coherence makes two cores writing unrelated variables on one cache line ping-pong it between them, how padding or alignment fixes that, and how NUMA adds cost for remote-socket memory, with an interactive simulation.
- [Multicore: Cache Coherence, False Sharing and NUMA](https://palakdebpatra.com/palak-engineering-atlas/os/32-multicore-caches-numa.html) — A course chapter on MESI cache coherence, why writes to a shared cache line force invalidations, false sharing and its fixes with padding or per-thread data, when CPU affinity helps, and how NUMA first-touch placement can cause remote-memory slowdowns.

## Packages and tools

- [numactl](https://github.com/numactl/numactl) — Linux CLI and libnuma library for NUMA memory policy and CPU binding (--membind, --cpunodebind, --interleave). · area: cli-terminal
- [taskset](https://man7.org/linux/man-pages/man1/taskset.1.html) — util-linux command that pins a process to specific CPUs. · area: cli-terminal
- [libnuma](https://man7.org/linux/man-pages/man3/numa.3.html) — Low-level Linux API for NUMA node binding and interleaving. · area: utilities
- [jemalloc](https://github.com/jemalloc/jemalloc) — General-purpose allocator with arena and NUMA-related placement controls. · area: utilities
- [tcmalloc](https://github.com/google/tcmalloc) — Google's thread-caching allocator, named for NUMA-aware allocation. · area: utilities
- [mimalloc](https://github.com/microsoft/mimalloc) — Microsoft's compact allocator with NUMA-aware arenas. · area: utilities
- [LMAX Disruptor](https://github.com/LMAX-Exchange/disruptor) — Java ring-buffer library designed to avoid false sharing. · area: messaging-queues
- [Kubernetes Topology Manager](https://kubernetes.io/docs/tasks/administer-cluster/topology-manager/) — Kubelet component that aligns pod CPU and memory to NUMA nodes. · area: devops-infra
- [numad](https://github.com/numad/numad) — Daemon that monitors NUMA topology and places processes automatically. · area: devops-infra
- [PostgreSQL](https://www.postgresql.org/) — Database whose NUMA tuning with numactl is discussed. · area: databases-orms
- [Redis](https://redis.io/) — In-memory store shown with numactl --interleave=all. · area: databases-orms
- [NumPy](https://numpy.org/) — Python array library, mentioned as a bridge to native NUMA-aware code. · area: utilities

## Worth learning next

- Node.js worker_threads and cluster on large hosts: process-per-core with pinning versus threads.
- Kubernetes Topology Manager and CPU Manager static policy for latency-sensitive pods.

## Source

- Issue on the web: https://thebackenddevelopers.substack.com/p/numa-aware-data-structures-the-cache
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a20669aa393c79b)
