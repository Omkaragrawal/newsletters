---
title: "Cache Coherence"
source: "The Coding Gopher"
date: 2026-12-23
topic: backend-apis
tags: [cpu-cache, concurrency, computer-architecture, caching]
link: "https://thecodinggopher.substack.com/p/cache-coherence"
gmail_thread: "1a29fc54df35f905"
---

## Summary

An explainer on how multi-core CPUs keep each core's private cache in agreement so that software still sees one shared memory. It shows the stale-copy problem (one core writes X, another keeps reading its old copy), the two guarantees every coherence protocol provides, the two ways to enforce them (snooping and directories), and walks through the MESI states. The email stops at the section on false sharing, so that part is not covered here.

## Key takeaways

- Coherence boils down to two guarantees: write propagation (a write eventually becomes visible to every core) and write serialization (every core sees writes to one address in the same order); everything else is implementation detail.
- Without coherence, a lock can look held to one core and free to another, and a "data ready" flag may never appear to flip for a reader.
- Snooping protocols broadcast every write on a shared bus and every cache listens; simple, but broadcast traffic grows fast with core count.
- Directory protocols track which caches hold each block and send targeted invalidations, which is why large multi-core and NUMA machines use them.
- MESI in one pass: a sole reader holds a line Exclusive, a second reader drops both to Shared, a write moves the writer to Modified and forces every other copy to Invalid, so the next read elsewhere must refetch.
- The cost is invalidation traffic: two cores writing to different variables on the same cache line still bounce the line between them (false sharing), which hurts hot counters in multithreaded code.

## Links

- [Cache Coherence](https://thecodinggopher.substack.com/p/cache-coherence) — The post itself; the email has no outbound content links, only course and sponsor promos (left out). (not read: from issue text)

## Worth learning next

- False sharing in practice: padding per-thread counters to a cache line, and how this shows up with Node.js worker_threads and SharedArrayBuffer/Atomics.
- Memory models and why coherence alone is not enough: ordering guarantees, fences, and the happens-before rules behind Atomics.

## Source

- Issue on the web: https://thecodinggopher.substack.com/p/cache-coherence
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a29fc54df35f905)
