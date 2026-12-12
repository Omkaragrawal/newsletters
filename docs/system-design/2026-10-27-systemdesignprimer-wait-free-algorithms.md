---
title: "Wait-Free Algorithms: High-Concurrency Design Without Traditional Locking"
source: "System Design Primer"
date: 2026-10-27
topic: system-design
tags: [concurrency, compare-and-swap, latency, performance]
link: "https://systemdesignprimer.substack.com/p/wait-free-algorithms-high-concurrency"
gmail_thread: "1a17c7d99316dbcd"
---

## Summary

Argues that the real cost of a lock is not the few tens of nanoseconds to take it but that your tail latency becomes hostage to whatever the lock holder is doing (preempted, page-faulted). It separates the three progress guarantees (blocking, lock-free, wait-free) and shows how wait-free structures bound every thread's work. The thesis: wait-free is a worst-case promise you pay for in the average case, so buy it only where tail latency is the product. The email covers the guarantees and the "helping" technique; the rest continues on the web.

## Key takeaways

- Blocking: one stalled thread can stall everyone. Lock-free: the system always progresses but a single thread can lose CAS retries indefinitely, so heavy contention turns retries into p99.9 latency. Wait-free: every thread completes in a bounded number of its own steps.
- Fetch-and-add is the simplest wait-free primitive: one indivisible instruction that never fails or retries. A hot counter implemented as a CAS loop is an easy win to switch (the JVM did this for atomic increments on x86 around Java 8).
- "Helping": a thread announces its intended operation in a shared per-thread array, then completes all pending operations it sees, including stalled peers'. With N threads, at most N operations are pending, which gives the step bound.
- Per-operation descriptors with sequence numbers ensure two helpers racing on the same slot apply it exactly once.
- Practical wait-free queues use a fast path (a few plain CAS attempts) and fall back to the announce/help slow path only under contention: lock-free speed when quiet, guaranteed progress when hot.

## Links

- [Wait-Free Algorithms: High-Concurrency Design Without Traditional Locking](https://systemdesignprimer.substack.com/p/wait-free-algorithms-high-concurrency) — The post itself, with no outbound links. The free part covers blocking, lock-free and wait-free progress guarantees, fetch-and-add, and the announce-and-help technique with a fast-path fallback before the paywall.

## Packages and tools

- [OpenJDK](https://openjdk.org/) — The Java runtime; the post uses the JVM's switch to a single fetch-and-add instruction for atomic increments on x86 (around Java 8) as an example of replacing a CAS retry loop. · area: runtime

## Worth learning next

- Atomics in Node.js (`Atomics.add`, `Atomics.compareExchange` on SharedArrayBuffer) for worker-thread counters and queues.
- Measuring contention-driven tail latency (p99.9) rather than averages in load tests.

## Source

- Issue on the web: https://systemdesignprimer.substack.com/p/wait-free-algorithms-high-concurrency
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a17c7d99316dbcd)
