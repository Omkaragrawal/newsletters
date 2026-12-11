---
title: "Day 83: Image Processing - Building an Image Proxy to Resize Uploads on the Fly"
source: "Build Discord With Java"
date: 2026-11-04
topic: backend-apis
tags: [load-shedding, backpressure, concurrency, thread-pools]
link: "https://javatsc.substack.com/p/day-83-image-processing-building"
---

## Summary

Day 83 of the Discord-in-Java series builds an image-resizing proxy and warns that the "virtual threads make concurrency free" instinct from earlier lessons is wrong for CPU-bound work. Decoding an image materializes a full bitmap in heap (tens of MB for a phone photo), so unbounded inline handling can pile up memory on many-core machines. A test with a small bounded queue showed the real benefit: the bounded version rejected excess requests instantly with 503s and stayed responsive, while the naive version had no way to say no. The email stops before the architecture section.

## Key takeaways

- Virtual threads help with many I/O waiters; they do nothing when CPU-bound work exceeds available cores.
- A compressed JPEG of a few hundred KB can decode to tens of MB in memory; Java's ImageIO decodes the whole image, unlike streaming native decoders such as libvips (one reason Go/C++ are common here).
- Use a bounded worker pool and queue for CPU-heavy tasks, sized to cores, and reject overflow quickly (503) instead of queuing forever.
- Admission control is a structural property of the code, not something the hardware provides; measure it on production-like core counts.

## Worth learning next

- Offload CPU-bound image work in Node.js to worker_threads (e.g. sharp/libvips) with a bounded queue and 503 load shedding.
- Kubernetes CPU limits and how they interact with worker pool sizing.
