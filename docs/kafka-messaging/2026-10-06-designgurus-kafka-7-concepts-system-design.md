---
title: "Kafka for System Design Interviews: 7 Concepts You Should Be Able to Explain"
source: "System Design Nuggets"
date: 2026-10-06
topic: kafka-messaging
tags: [kafka, event-streaming, append-only-log, system-design-interview]
link: "https://designgurus.substack.com/p/kafka-in-system-design-7-core-concepts"
gmail_thread: "1a10ee9c070af7b5"
---

## Summary

A first-principles guide to seven Kafka concepts and the trade-offs behind each, written for system design interviews. The email carries only the opening and the first concept (the log) plus the start of the second (topics and partitions); the remaining concepts are in the web version.

## Key takeaways

- Kafka is a distributed persistent log, not a message queue: RabbitMQ, SQS and ActiveMQ delete messages after acknowledgement, while Kafka retains them for a configured period whether or not they were consumed.
- Retention is what enables event sourcing (the log as source of truth), stream processing and temporal decoupling, and lets a service added months later replay full history to build its state.
- Append-only writes are sequential, which is far faster than random writes; reads of a range are sequential too, and Kafka leans on the OS page cache instead of its own buffer pool, so hot data is served from RAM.
- Each consumer keeps its own offset, so consumers never block each other; a crashed consumer resumes from its last committed offset, and one that hit a bug can reset its offset and reprocess.
- A record has an optional key (used for partitioning), a value, headers and a timestamp; Kafka stores bytes and never interprets payloads.
- A topic is the logical name for a stream of related events (for example `OrderPlaced` events on an `orders` topic).

## Worth learning next

- Partition keys, ordering guarantees and consumer group rebalancing
- Log compaction versus time-based retention

## Source

- Issue on the web: https://designgurus.substack.com/p/kafka-in-system-design-7-core-concepts
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a10ee9c070af7b5)
