---
title: "Day 40: Error Handling in Connect"
source: "Hands On Kafka"
date: 2026-12-25
topic: kafka-messaging
tags: [kafka-connect, error-handling, dead-letter-queue, testing, kafka]
link: "https://handsonkafka.substack.com/p/day-40-error-handling-in-connect-830"
gmail_thread: "1a2ab77361d520d2"
---

## Summary

The last lesson of Module 4 (Data Integration and Connect) in the StreamSocial Kafka course, Java and Spring Boot edition. It builds a ModerationResultSinkConnector that finally consumes the content-moderation-queue topic created on Day 19 and writes each moderation event to Postgres as a durable log. The real subject is the boundary between what a sink task's own code does with a bad record and what Kafka Connect's error-handling framework does, and why the demo deliberately uses converter-stage failures. It ends on the difference between what a fast unit test can prove and what needs a real Connect worker.

## Key takeaways

- A sink task's only job with a malformed record is to throw a clear, specific exception; whether that fails the task, is logged and skipped, or goes to a dead-letter topic is decided by Connect's runtime through `errors.tolerance` in the connector config, which the task code can't see or influence.
- Connect can catch failures at several stages (key conversion, value conversion, transformations, and the sink's `put()`); converter-stage failures are the reliable case to build on because each record is converted on its own, so the bad record is identified unambiguously.
- An exception thrown inside a batched `put()` is murkier: whether it is pinned to one record or fails the whole batch depends on Connect's retry and tolerance machinery, so don't design a DLQ strategy that assumes per-record attribution there.
- Split the proof: a seconds-long test against an ephemeral Postgres (Testcontainers) proves the task inserts good records and throws on bad ones, but only a real worker consuming real bytes can prove a bad record lands on content-moderation-dlq instead of crashing the task or disappearing, so that part lives in a verification script.
- Each moderation event is its own record, not an aggregate, so unlike the Day 33 hashtag sink this connector needs no conflict-resolution rule in its upsert.

## Links

- [Day 40: Error Handling in Connect](https://handsonkafka.substack.com/p/day-40-error-handling-in-connect-830) — The lesson itself; the email stops after the testing section, and the post continues with the code, connector config and the DLQ verification script. (not read: from issue text)

## Packages and tools

- [Kafka Connect](https://kafka.apache.org/documentation/#connect) — Connector framework whose runtime owns error tolerance, retries and dead-letter routing for sink connectors. · area: messaging-queues
- [PostgreSQL](https://www.postgresql.org/) — Sink target that stores every moderation event as a durable log. · area: databases-orms
- [Testcontainers](https://testcontainers.com/) — Runs the throwaway Postgres for the fast sink-task test. · area: testing

## Worth learning next

- Connect's error settings in detail: `errors.tolerance`, `errors.retry.timeout`, `errors.deadletterqueue.topic.name` and context headers, and what each does at each stage.
- Dead-letter topic design for your own consumers (Node.js with KafkaJS or similar): what to put in headers so a bad record can be replayed later.
- Kafka Streams, which Module 5 starts next.

## Source

- Issue on the web: https://handsonkafka.substack.com/p/day-40-error-handling-in-connect-830
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a2ab77361d520d2)
