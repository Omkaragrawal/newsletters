---
title: "Day 49 - Engagement scores that survive a crash"
source: "Hands On Kafka"
date: 2026-11-23
topic: kafka-messaging
tags: [kafka, kafka-streams, state-stores, exactly-once, recovery]
link: "https://handsonkafka.substack.com/p/day-49-engagement-scores-that-survive"
gmail_thread: "1a206963783cc78f"
---

## Summary

A hands-on lesson on how a Kafka Streams application rebuilds local state after a crash, a lost disk or a partition moving to another machine. It covers changelog topics, checkpoint files, restore modes and the transactional details that decide whether recovery takes seconds or minutes, and it builds a dashboard to prove nothing is lost or double-counted.

## Key takeaways

- The local RocksDB store is a cache; the compacted `<application.id>-<store>-changelog` topic is the source of truth, so restore cost scales with distinct keys, not events.
- One changelog partition per task means a single task can be moved and rebuilt by reading one partition.
- The `.checkpoint` file records how far the local store matches the changelog. With `exactly_once_v2` it is deleted while processing and only rewritten on clean shutdown, so a `kill -9` forces a full replay while a SIGTERM replays almost nothing.
- Restore reads with `isolation.level=read_committed`, so records from aborted transactions never come back and a crash cannot double-count.
- Recovery slowdowns: zombie transactions hold back the last stable offset until the new instance calls `initTransactions()` (fence first, then restore), and without static membership (`group.instance.id`) a hard kill waits out `session.timeout.ms` (45 s default).
- Buy recovery time with standby replicas (`num.standby.replicas`), warmup replicas (`acceptable.recovery.lag`) and compaction tuning; a 50 GB store at 100 MB/s takes over eight minutes to restore.

## Links

- [Day 49 - Engagement scores that survive a crash](https://handsonkafka.substack.com/p/day-49-engagement-scores-that-survive) — The lesson itself; the free part covers changelog topics, checkpoint files, read-committed restore and recovery tuning, and the Recovery Control Room build is in the paid section. (not read: paywall)

## Packages and tools

- [Apache Kafka](https://kafka.apache.org) — Distributed event streaming platform the whole course is built on. · area: messaging-queues
- [Kafka Streams](https://kafka.apache.org/documentation/streams/) — Stream processing library whose changelog-backed state stores, standby replicas and warmup replicas the lesson explains. · area: messaging-queues
- [RocksDB](https://rocksdb.org) — Embedded key-value store that holds each task's local state on disk. · area: databases-orms
- [Apache Samza](https://samza.apache.org) — LinkedIn's stream processor where the changelog-backed local state model originated. · area: messaging-queues

## Worth learning next

- Kafka transactions and exactly-once semantics, and what the KafkaJS/Node ecosystem supports of them.
- Static group membership and cooperative rebalancing to cut deploy-time disruption.

## Source

- Issue on the web: https://handsonkafka.substack.com/p/day-49-engagement-scores-that-survive
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a206963783cc78f)
