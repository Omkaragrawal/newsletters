---
title: "How to Write High-Performance Code"
source: "ByteByteGo"
date: 2026-01-28
topic: architecture
tags: [performance, profiling, cpu-cache, memory-allocation, data-structures]
link: "https://blog.bytebytego.com/p/how-to-write-high-performance-code"
gmail_thread: "19c057541c17bd4c"
---

## Summary

A language-agnostic guide to the "critical 3%" in Knuth's full premature-optimisation quote: the code where speed really matters. It covers estimating costs by order of magnitude before writing code, profiling with realistic workloads (and what to do with a flat profile), algorithm and data-structure wins, memory locality and cache lines, cutting allocations, skipping unnecessary work, API design for efficiency, and knowing when to stop optimising.

## Key takeaways

- Do the back-of-the-envelope maths first: one million records with one 50 ms database call each is about 14 hours; batching 1,000 records per call cuts it to about 50 seconds.
- Measure before optimising: intuition about bottlenecks is usually wrong. When a profile is flat (no function dominates), look for structural changes higher up the call chain or accumulate many small wins.
- Algorithm choice beats micro-tuning: replacing a nested-loop membership check (O(N^2), a million comparisons for two 1,000-item lists) with a hash-set lookup (O(N)) is a 10x to 100x win.
- Locality matters as much as complexity: CPUs fetch 64-byte cache lines, so contiguous arrays of values beat arrays of pointers and linked lists; smaller types (8-bit instead of 64-bit) fit eight times as many values per line.
- Allocations cost twice (allocator/GC work and scattered cache lines): pre-size containers, reuse objects across loop iterations, move instead of copy, and prefer bulk-allocated vectors over per-element maps and sets.
- Avoid work: fast paths for the common 80% case, precompute loop invariants, cache repeated results, evaluate lazily and bail out early on cheap checks.
- Watch hidden costs in hot paths: disabled-but-checked logging, repeated validation inside tight loops (validate once at module boundaries), and string concatenation in loops (use a builder). In JavaScript, typed arrays beat regular arrays for numeric data.
- Stop when targets are met: roughly 20% of code takes 80% of runtime; past that, extra optimisation costs readability and developer time.

## Worth learning next

- Profiling Node.js services under realistic load: `--cpu-prof`, flame graphs (0x, Clinic.js) and heap snapshots to find allocation-heavy paths.
- Batching and N+1 elimination in data access (DataLoader-style batching, bulk queries) as the backend version of the "estimate first" example.

## Source

- Issue on the web: https://blog.bytebytego.com/p/how-to-write-high-performance-code
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19c057541c17bd4c)
