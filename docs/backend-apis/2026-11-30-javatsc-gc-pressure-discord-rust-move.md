---
title: "Day 90: Post-Mortem & Future - What Breaks Next, and Discord's Move to Rust"
source: "Build Discord With Java"
date: 2026-11-30
topic: backend-apis
tags: [garbage-collection, performance, jvm, rust, caching]
link: "https://javatsc.substack.com/p/day-90-post-mortem-and-future-what"
---

## Summary

The final lesson of a build-Discord-in-Java course revisits why Discord rewrote its Read States service from Go to Rust: a huge, constantly-churning live cache made the garbage collector cause latency spikes every couple of minutes. The author reproduces the shape on the JVM and shows that changing data representation (primitive arrays instead of millions of objects) cuts GC time 50-79x, while arguing that a language rewrite is justified only for a measured, isolated hot path.

## Key takeaways

- Discord's Read States service saw 10-40 ms latency spikes roughly every two minutes because the GC had to trace millions of live cache entries.
- On G1, 5M boxed entries cost 645-873 ms cumulative GC time versus 11-14 ms for the same data in four primitive arrays: a tracing GC's cost scales with the live reference graph, not bytes.
- Packing data in primitive arrays is the same trick Cassandra caches, Lucene postings and Netty buffer pools use.
- Measure GC time via `GarbageCollectorMXBean` deltas rather than wall-clock, and isolate one variable per benchmark.
- Treat GC pause time and old-gen live object count as first-class latency metrics; byte-based heap dashboards hide object-count problems.
- Discord ported one service, not the platform; demand a measured, isolated problem before a language change.

## Worth learning next

- V8 garbage collection in Node.js: large in-memory caches, `--max-old-space-size`, and typed arrays/Buffers to reduce GC pressure.
- Measuring GC pauses in Node.js with `perf_hooks` and `--trace-gc`.
