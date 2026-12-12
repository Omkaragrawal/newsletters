---
title: "Day 83: Image Processing - Building an Image Proxy to Resize Uploads on the Fly"
source: "Build Discord With Java"
date: 2026-11-04
topic: backend-apis
tags: [load-shedding, backpressure, concurrency, thread-pools]
link: "https://javatsc.substack.com/p/day-83-image-processing-building"
gmail_thread: "1a1a43bdff4ac7ad"
---

## Summary

Day 83 of the Discord-in-Java series builds an image-resizing proxy and warns that the "virtual threads make concurrency free" instinct from earlier lessons is wrong for CPU-bound work. Decoding an image materializes a full bitmap in heap (tens of MB for a phone photo), so unbounded inline handling can pile up memory on many-core machines. A test with a small bounded queue showed the real benefit: the bounded version rejected excess requests instantly with 503s and stayed responsive, while the naive version had no way to say no. The email stops before the architecture section.

## Key takeaways

- Virtual threads help with many I/O waiters; they do nothing when CPU-bound work exceeds available cores.
- A compressed JPEG of a few hundred KB can decode to tens of MB in memory; Java's ImageIO decodes the whole image, unlike streaming native decoders such as libvips (one reason Go/C++ are common here).
- Use a bounded worker pool and queue for CPU-heavy tasks, sized to cores, and reject overflow quickly (503) instead of queuing forever.
- Admission control is a structural property of the code, not something the hardware provides; measure it on production-like core counts.

## Links

- [Day 83: Image Processing - Building an Image Proxy to Resize Uploads on the Fly](https://javatsc.substack.com/p/day-83-image-processing-building) — The lesson itself, which has no outbound links: it explains why CPU-bound image decoding breaks the virtual-thread instinct, and compares a naive inline resizer with a bounded queue that sheds load with instant 503s.

## Packages and tools

- [libvips](https://www.libvips.org/) — Native image-processing library that streams an image through the pipeline instead of decoding the whole bitmap, cited as why Go/C++ pipelines are common. · area: utilities
- [Java ImageIO](https://docs.oracle.com/javase/8/docs/api/javax/imageio/ImageIO.html) — The JDK's image codec API; it decodes the full image into a BufferedImage up front, which is the memory cost the lesson measures. · area: utilities
- [JEP 444: Virtual Threads](https://openjdk.org/jeps/444) — Lightweight JVM threads that help many I/O waiters but do nothing for CPU-bound work beyond the core count. · area: runtime
- [Spring Boot](https://spring.io/projects/spring-boot) — Java application framework the course contrasts against (each lesson opens with a "Spring Boot trap"). · area: web-frameworks

## Worth learning next

- Offload CPU-bound image work in Node.js to worker_threads (e.g. sharp/libvips) with a bounded queue and 503 load shedding.
- Kubernetes CPU limits and how they interact with worker pool sizing.

## Source

- Issue on the web: https://javatsc.substack.com/p/day-83-image-processing-building
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a1a43bdff4ac7ad)
