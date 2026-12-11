---
title: "WebSockets are Costly, DON'T USE them"
source: "System Design From Scratch"
date: 2026-11-15
topic: system-design
tags: [websockets, performance, shared-memory, video-streaming, cost-optimization]
link: "https://systemdesignfromscratch.org/p/websockets-are-costly-dont-use-them"
---

## Summary

A case study of Recall.ai's meeting-bot pipeline, where headless Chromium bots streamed raw decoded video to an encoder over WebSockets. Profiling showed most CPU time went to memcpy/memmove inside the WebSocket send and receive paths, not to video encoding. The team evaluated TCP and Unix domain sockets, rejected both because of user-to-kernel copies, and built a lock-free shared-memory ring buffer instead to cut CPU per bot and the AWS bill.

## Key takeaways

- Profile before optimising: the assumed hotspot (encoding) was wrong; memory copies in the transport dominated.
- Raw 1080p30 video is roughly 93 MB/s (p99 around 150 MB/s), so per-byte transport overhead becomes the bottleneck.
- WebSocket costs at this scale: Chromium fragments messages over ~131 KB (a 3 MB frame becomes ~24 frames), and client-to-server masking XORs every byte.
- TCP and Unix domain sockets still copy data between user space and kernel space; only shared memory avoids the copy.
- The ring buffer used three pointers (write, peek, read), atomic pointer updates, and named semaphores for signalling, giving zero-copy reads for a single consumer and many producers.
- Goal was to halve CPU per bot (4 cores to 2) and cut cloud cost by at least 50%.

## Worth learning next

- Zero-copy techniques and shared memory IPC, and when Node.js worker_threads with SharedArrayBuffer/Atomics fit similar problems.
- WebSocket protocol internals (framing, masking, backpressure) for real-time Node.js services.
- CPU profiling with flame graphs (perf, 0x/clinic.js for Node) to find hidden copy costs.
