---
title: "Async systems scale your system… and your problems."
source: "System Design Classroom"
date: 2026-03-28
topic: kafka-messaging
tags: [event-driven, partitioning, kafka, sqs, consistency, hot-keys]
link: "https://newsletter.systemdesignclassroom.com/p/async-systems-scale-your-system-and-your-problems"
gmail_thread: "19d348fe71088c9b"
---

## Summary

Raul Junco opens with an IoT example: a "door open" and a "lock door" event from the same device land on a shared topic, parallel consumers process them out of order, and the door ends up open even though every component did its job and no alert fired. He argues async pipelines trade implicit ordering for throughput, so ordering has to be designed back in where state lives: group related messages by entity and process each group sequentially, while unrelated groups stay parallel. The real design decision is the grouping key, which also decides where hot partitions appear.

## Key takeaways

- Enforce ordering per entity that owns state (device, user, order), never globally: route every event for one entity to the same lane (Kafka partition key, SQS FIFO message group ID, Azure Service Bus session ID) and keep lanes parallel.
- Reordering comes from parallel consumers, retries that push older messages ahead of newer ones, variable network delay and batching; infrastructure can be "correct" while the business invariant ("lock means locked") is broken.
- The grouping key defines your concurrency model: too broad (e.g. tenant id where one tenant owns millions of devices) collapses parallelism into a hot group; too granular or random splits related events and loses ordering.
- Sequential processing inside a group means one slow message delays everything behind it, and skewed traffic creates hot partitions that only show up under real load; fixing that means changing the key, not adding consumers.
- Design sequencing and state transitions before adding parallelism; otherwise the timing of async delivery decides your final state.

## Packages and tools

- [Apache Kafka](https://kafka.apache.org/) — Event streaming platform; ordering is guaranteed only within a partition, chosen by the partition key. · area: messaging-queues
- [Amazon SQS FIFO queues](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/FIFO-queues.html) — Queues that keep order within a message group ID. · area: messaging-queues
- [Azure Service Bus](https://learn.microsoft.com/en-us/azure/service-bus-messaging/message-sessions) — Message broker whose sessions give sequential handling per session ID. · area: messaging-queues

## Worth learning next

- Choosing Kafka partition keys for your own event streams and measuring partition skew (consumer lag per partition).
- Handling out-of-order and retried events with version numbers or sequence checks in consumers (idempotent, monotonic state updates).
- SQS FIFO message groups versus Kafka partitions for per-entity ordering on AWS.

## Source

- Issue on the web: https://newsletter.systemdesignclassroom.com/p/async-systems-scale-your-system-and-your-problems
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19d348fe71088c9b)
