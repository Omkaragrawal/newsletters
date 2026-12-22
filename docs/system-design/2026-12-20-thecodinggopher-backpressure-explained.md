---
title: "Backpressure Explained"
source: "The Coding Gopher"
date: 2026-12-20
topic: system-design
tags: [backpressure, load-shedding, flow-control, bounded-queues, kafka, grpc]
link: "https://thecodinggopher.substack.com/p/backpressure-explained"
gmail_thread: "1a2901bfe84e6bf4"
---

## Summary

Backpressure is a system pushing back on its senders when it can't keep up, so the sender slows instead of the receiver falling over. The post shows how an unbounded queue turns a sustained overload into rising latency, wasted work and finally an out-of-memory crash, then lays out the only four responses to excess work. It explains backpressure in TCP, credit-based flow control in Reactive Streams, HTTP/2 and gRPC, Kafka's pull model and RabbitMQ prefetch, and ends with design rules and trade-offs.

## Key takeaways

- A queue smooths bursts but can't fix a sustained mismatch: at 1,000 req/s in and 600 processed, the queue holds 24,000 after a minute and new requests wait 40 s, past every client timeout, so the service works at full speed on requests nobody is waiting for while retries add more load (Little's law: items in system = arrival rate x time in system).
- There are only four options under overload: a bounded buffer, shedding load (fast 429/503 or dropping oldest/least important), slowing the sender (backpressure proper), and scaling out (slow and finite, so a complement). An unbounded queue is just option 1 with the decision postponed until the crash.
- TCP has backpressure built in: a reader that stops reading fills the kernel buffer, the advertised window drops to zero, and the sender's `write()` blocks or returns `EAGAIN`.
- The general pattern is credit-based pull: Reactive Streams' `request(n)`, HTTP/2 and gRPC per-stream and per-connection windows, Kafka consumers that fetch when ready (lag builds safely on disk and becomes the scaling signal). Push brokers need explicit limits, such as RabbitMQ's `basic.qos` prefetch and blocking publishers on low memory or disk.
- Design rules: bound every queue, cap concurrency (in-flight requests) not just rate, propagate deadlines and drop work whose caller has given up, retry with capped backoff and jitter, and alert on queue depth and consumer lag rather than CPU.
- Trade-offs: blocking is lossless but pushes the problem upstream until something at the edge must reject; shedding keeps accepted work fast at the cost of errors; big buffers smooth spikes but add latency and hide trouble.

## Links

- [Backpressure Explained](https://thecodinggopher.substack.com/p/backpressure-explained) — The post itself (no outbound content links beyond course promotions): the overload arithmetic, four options, protocol examples and design rules. (not read: from issue text)

## Packages and tools

- [Apache Kafka](https://kafka.apache.org/) — Pull-based log where slow consumers build lag instead of being overwhelmed. · area: messaging-queues
- [RabbitMQ](https://www.rabbitmq.com/) — Push broker that uses consumer prefetch limits and publisher blocking for backpressure. · area: messaging-queues
- [gRPC](https://grpc.io/) — RPC framework whose streams inherit HTTP/2 flow-control windows. · area: http-networking
- [Reactive Streams](https://www.reactive-streams.org/) — Standard for async streams with demand signalled through `request(n)`. · area: utilities
- [Project Reactor](https://projectreactor.io/) — JVM Reactive Streams implementation. · area: utilities
- [RxJava](https://github.com/ReactiveX/RxJava) — Reactive extensions for the JVM with backpressure support. · area: utilities
- [Akka Streams](https://doc.akka.io/libraries/akka-core/current/stream/index.html) — Stream processing toolkit built on Reactive Streams backpressure. · area: utilities

## Worth learning next

- Backpressure in Node.js streams: `highWaterMark`, the return value of `write()`, the `drain` event and `stream.pipeline()`, plus bounding async work with a concurrency limiter.
- Kafka consumer tuning under load: `max.poll.records`, pause/resume on partitions, and lag-based autoscaling (KEDA on Kubernetes).

## Source

- Issue on the web: https://thecodinggopher.substack.com/p/backpressure-explained
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a2901bfe84e6bf4)
