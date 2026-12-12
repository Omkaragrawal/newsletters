---
title: "WebSockets are Costly, DON'T USE them"
source: "System Design From Scratch"
date: 2026-11-15
topic: system-design
tags: [websockets, performance, shared-memory, video-streaming, cost-optimization]
link: "https://systemdesignfromscratch.org/p/websockets-are-costly-dont-use-them"
gmail_thread: "1a1dec2793d2cb88"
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
- Recall.ai's own post reports the result: bot CPU dropped by up to 50% and the change saved more than $1M a year on AWS.

## Links

- [How WebSockets cost us $1M on our AWS bill](https://www.recall.ai/blog/how-websockets-cost-us-1m-on-our-aws-bill) — Recall.ai's own write-up: profiling showed that moving raw video from headless Chromium to the encoder over loopback WebSockets burned most bot CPU on memory copies, fragmentation and masking. After ruling out TCP and Unix domain sockets they built a lock-free shared-memory ring buffer with zero-copy reads, cutting bot CPU by up to half and saving over $1M a year.
- [Maximum transmission unit](https://en.wikipedia.org/wiki/Maximum_transmission_unit) — Wikipedia's article on MTU, the largest data unit a network layer can send in one transaction, covering fragmentation, Path MTU Discovery and typical sizes such as 1500 bytes for Ethernet. The link target was identified from the anchor text because the email only had a tracking redirect.
- [GStreamer](https://gstreamer.freedesktop.org/) — Home of the open-source multimedia framework for building playback, streaming, WebRTC and capture pipelines; it currently lists the 1.28 stable series. The link target was identified from the anchor text.
- [GStreamer compositor](https://gstreamer.freedesktop.org/documentation/compositor/index.html) — Docs for the compositor element, which merges several video streams into one output using the largest input's size and fastest input's frame rate, with per-input position, scale and alpha. The link target was identified from the anchor text.

## Packages and tools

- [Chromium](https://www.chromium.org/) — Open-source browser run headless as the meeting bot; its WebSocket implementation fragments messages above about 131 KB. · area: frontend-ui
- [websockets (Python)](https://github.com/python-websockets/websockets) — Python WebSocket library on the receiving side, where profiling found much of the memcpy time (the article names Python WebSockets without naming the exact package). · area: http-networking
- [GStreamer](https://gstreamer.freedesktop.org/) — Multimedia framework the media pipeline is built on, supporting RTMP, HLS and SRT outputs. · area: utilities

## Worth learning next

- Zero-copy techniques and shared memory IPC, and when Node.js worker_threads with SharedArrayBuffer/Atomics fit similar problems.
- WebSocket protocol internals (framing, masking, backpressure) for real-time Node.js services.
- CPU profiling with flame graphs (perf, 0x/clinic.js for Node) to find hidden copy costs.

## Source

- Issue on the web: https://systemdesignfromscratch.org/p/websockets-are-costly-dont-use-them
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a1dec2793d2cb88)
