---
title: "Lesson 89: Capacity Planning"
source: "Hands On Kafka"
date: 2026-12-30
topic: kafka-messaging
tags: [kafka, kafka-streams, capacity-planning, rocksdb]
link: "https://handsonkafka.substack.com/p/lesson-89-capacity-planning"
gmail_thread: "1a2c536fc70531e7"
---

## Summary

Lesson 89 of the Uber-Lite course sizes disk and CPU for a Kafka Streams app with a three-term model fed by a small pilot run. It shows why the two common shortcuts both fail: sizing from live state underestimates the source topic, and sizing state from event volume buys hardware for data never stored. Disk is split into the source topic (scales with rate x retention), the compacted changelog (scales with live keys) and local RocksDB state (live keys x space amplification x copies). CPU is sized from measured per-thread throughput at peak, capped by partition count. A Java lab and verify script check the model against measured broker bytes.

## Key takeaways

- Size the three disk terms separately: source topic = rate x retention seconds x bytes/record x RF; changelog = live keys x bytes/key x compaction slack x RF; local state = live keys x bytes/key x RocksDB space amplification x (1 + standbys). Retention only moves the first term.
- The scale gap is huge: 3,000 events/s for 24 h at 100 B and RF 3 is about 77.8 GB (544 GB at the default 168 h), while one copy of the per-driver state is about 1.3 MB — the source topic is around 60,000 times larger.
- Budget up to about 2x compaction slack for changelogs at the default `min.cleanable.dirty.ratio` of 0.5, because uncleaned tails linger.
- Threads = ceil(peak rate / (per-thread rate x 60% target utilisation)); one partition feeds exactly one StreamThread, so threads beyond the partition count sit idle — the fix is more partitions.
- Under-sizing fails hard: a full broker disk stops accepting writes, and a full state disk kills the instance and forces a changelog replay elsewhere; size so data fills only about 70% of disk.
- Measure bytes per record with a pilot (batching and headers change it), and don't apply one safety multiplier to everything, which hides which term dominates.

## Links

- [Lesson 89: Capacity Planning](https://handsonkafka.substack.com/p/lesson-89-capacity-planning) — The lesson itself, read from the email.
- [uber-lite-p lesson 89 code](https://github.com/sysdr/uber-lite-p/tree/main/lesson89/lesson-89-capacity-planning) — Lab project with the `CapacityModel` calculator, load generator and `verify.sh` checks. (not read: from issue text)

## Packages and tools

- [Apache Kafka](https://kafka.apache.org/) — Event streaming platform; broker retention and compaction drive the disk terms. · area: messaging-queues
- [Kafka Streams](https://kafka.apache.org/documentation/streams/) — Stream processing library whose state stores and changelogs are sized here. · area: messaging-queues
- [RocksDB](https://rocksdb.org/) — Embedded key-value store behind Kafka Streams state; SST space amplification adds to disk. · area: databases-orms
- [node_exporter](https://github.com/prometheus/node_exporter) — Prometheus exporter for host metrics such as free filesystem bytes. · area: observability

## Worth learning next

- Model hot partitions and key skew, since uniform hashing hides per-broker and per-thread hot spots.
- Pair this disk plan with a RocksDB memory budget (block cache, memtables) for the same app.

## Source

- Issue on the web: https://handsonkafka.substack.com/p/lesson-89-capacity-planning
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a2c536fc70531e7)
