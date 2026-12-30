---
title: "Lesson 88: Standby Replicas"
source: "Hands On Kafka"
date: 2026-12-26
topic: kafka-messaging
tags: [kafka-streams, state-stores, failover, rocksdb, kafka]
link: "https://handsonkafka.substack.com/p/lesson-88-standby-replicas"
gmail_thread: "1a2b09db64a2b848"
---

## Summary

A lesson in the Uber-Lite course (Module 7, Operations and Scale) on Kafka Streams standby replicas. With the default of zero standbys, a failed instance's tasks must rebuild their RocksDB stores by replaying the whole changelog, which can take hours for large stores while lookups are blind. Setting one standby replica keeps a warm copy on another instance that tails the changelog, so failover only replays a small tail. The lesson also defines how reads should label themselves (stale, partial) in each degraded mode and which alternatives were rejected.

## Key takeaways

- Failover without standbys has three phases (detect the dead member via `session.timeout.ms`, rebalance, restore from the changelog), and only the restore depends on state size: hundreds of GB can mean hours before the new owner can answer.
- `num.standby.replicas=1` gives each task a standby on another instance that never reads the input topic; it only applies the task's changelog to its own local RocksDB, so on promotion it replays just the records it had not applied yet.
- Reads must say what they are: during restore return "I don't know" (`partial: true`), never an empty 200 that tells a rider their driver does not exist; standby reads are flagged `stale: true`, and unknown lag counts as stale.
- Degraded modes: active dies (promote standby, stale until caught up), standby lagging (serve, flag stale, misses are partial), no local replica (`servedBy: none`, partial), remote active unreachable (fall back to the local replica with the same flags), restart (reopen the on-disk store and replay only the gap).
- Rejected options: a bigger session timeout only delays detection; faster restore settings shrink but never remove replay; reading only from the active is consistent but gives no answers during failover; more than one standby costs another full copy and one covers a single failure.
- Cost: every standby doubles stores and changelog traffic per instance and counts against the bounded RocksDB memory budget from Lesson 87, so size that budget for active plus standby stores. Keep the changelog topic replicated with `min.insync.replicas=2`.

## Worth learning next

- Kafka Streams interactive queries and how to route a lookup to the active or a standby with lag checks.
- Designing API responses that signal staleness or partial results instead of returning false negatives.

## Source

- Issue on the web: https://handsonkafka.substack.com/p/lesson-88-standby-replicas
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a2b09db64a2b848)
