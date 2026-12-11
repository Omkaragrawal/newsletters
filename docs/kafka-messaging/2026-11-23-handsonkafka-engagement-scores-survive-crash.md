---
title: "Day 49 - Engagement scores that survive a crash"
source: "Hands On Kafka"
date: 2026-11-23
topic: kafka-messaging
tags: [kafka, kafka-streams, state-stores, exactly-once, recovery]
link: "https://handsonkafka.substack.com/p/day-49-engagement-scores-that-survive"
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

## Worth learning next

- Kafka transactions and exactly-once semantics, and what the KafkaJS/Node ecosystem supports of them.
- Static group membership and cooperative rebalancing to cut deploy-time disruption.
