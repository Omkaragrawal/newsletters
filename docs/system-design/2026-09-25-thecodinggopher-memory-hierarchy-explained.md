---
title: "The Memory Hierarchy Explained"
source: "The Coding Gopher"
date: 2026-09-25
topic: system-design
tags: [performance, caching, cpu-cache, data-structures]
link: "https://thecodinggopher.substack.com/p/the-memory-hierarchy-explained"
gmail_thread: "1a0d503590f18725"
---

## Summary

A walk down the memory pyramid from CPU registers through L1/L2/L3 caches, RAM, SSDs and finally HDD and cloud storage, explaining why each level trades speed for capacity and cost. It then covers the two locality principles that make caching work and shows why data layout (arrays versus linked lists) decides how often the CPU stalls on a cache miss.

## Key takeaways

- A miss in L1, L2 and L3 sends the CPU to RAM and stalls it for hundreds of cycles, so contiguous data layouts (arrays) beat pointer-chasing ones (linked lists) for sequential work.
- Registers run at core speed; L1 is split into instruction (L1i) and data (L1d) caches so fetch and load do not contend; L2 is per core; L3 is shared by all cores and also speeds up inter-core data sharing.
- Hardware always moves a whole cache line (usually 64 bytes on x86 and ARM), which is why spatial locality pays off.
- Temporal locality keeps recently used data high in the hierarchy; prefetchers and speculative execution guess the next lines.
- The "memory wall" is the latency gap between fast cores and DRAM across the memory bus; NVMe SSDs are microseconds, spinning disks milliseconds.

## Links

- [The Memory Hierarchy Explained](https://thecodinggopher.substack.com/p/the-memory-hierarchy-explained) — The post itself; its other links are a sponsor slot.

## Worth learning next

- How V8 lays out objects and arrays (hidden classes, packed vs holey arrays) and what that means for cache-friendly Node.js code.
- Latency numbers every programmer should know, as a basis for capacity estimates in system design.

## Source

- Issue on the web: https://thecodinggopher.substack.com/p/the-memory-hierarchy-explained
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0d503590f18725)
