---
title: "What a Supermarket Checkout Line Can Teach You About Message Queues"
source: "System Design One"
date: 2026-01-31
topic: kafka-messaging
tags: [message-queues, queues, throughput, latency, horizontal-scaling]
link: "https://newsletter.systemdesign.one/p/what-is-a-message-queue"
gmail_thread: "19c1409df3fa9e5c"
---

## Summary

Issue #118 explains message queues through a supermarket checkout: the line is the queue, cashiers are consumers, and "Next!" is the acknowledgement. It covers FIFO ordering, why queues absorb bursts, scaling consumers out or up, watching queue length, throughput and latency, and the trade-offs of priority queues. The rest of the post (later sections beyond priority queues) is for paid members.

## Key takeaways

- A queue exists to absorb bursts: put work you can't handle right now but must handle later (say, photo uploads during a spike) into a queue and process it at the consumers' pace.
- A queue that grows faster than it drains means demand exceeds capacity; that is the signal to scale consumers horizontally (more workers) or vertically (faster workers).
- Consumers must acknowledge each message; without an ack the broker can't tell success from failure and has to redeliver, so handlers should be safe to run twice.
- Monitor queue depth, throughput and per-message latency together: low throughput usually means too few or unevenly loaded workers; high latency usually means slow code, a lagging database or a busy network.
- Priority queues let urgent messages jump ahead but can starve low-priority work, lose FIFO predictability and are harder to debug; use them only where speed truly matters.

## Packages and tools

- [Eraser](https://www.eraser.io) — Diagramming tool used for the issue's block diagrams. · area: utilities

## Worth learning next

- Consumer lag monitoring and autoscaling consumers on lag (for example KEDA with Kafka or SQS queue depth on AWS).
- Idempotent consumers and redelivery handling with at-least-once delivery in a Node.js worker.

## Source

- Issue on the web: https://newsletter.systemdesign.one/p/what-is-a-message-queue
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19c1409df3fa9e5c)
