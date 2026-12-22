---
title: "Day 15: Custom Partitioning Logic"
source: "Hands On Kafka"
date: 2026-09-27
topic: kafka-messaging
tags: [kafka, partitioning, testing, data-locality]
link: "https://handsonkafka.substack.com/p/day-15-custom-partitioning-logic-bf9"
gmail_thread: "1a0e1ffc966cc701"
---

## Summary

A lesson in the Kafka Mastery (StreamSocial, Java/Spring Boot) course that builds a `GeoAwarePartitioner` implementing Kafka's `Partitioner` interface. Keys look like `eu-west:post-42`: the region picks a contiguous block of partitions and a murmur2 hash of the rest picks the partition inside that block. It covers two edge cases, why the partitioner is not yet wired into the live producer, and how to unit-test a partitioner with no broker.

## Key takeaways

- Use a custom partitioner only when routing must depend on more than the key's hash (here, regional locality); otherwise the default "same key, same partition" is right.
- Two-level routing: region chooses a range (split as evenly as possible, remainder to lower-index regions), murmur2 of the real key chooses within it; same region and key always map to the same partition, and regions never overlap.
- Fewer partitions than regions: share partitions via `regionIndex % numPartitions` instead of creating a zero-size range that would crash on `% 0`.
- Malformed, unknown or null keys fall back to whole-topic hashing instead of throwing, because one producer instance shares the partitioner across all sends and an exception can disrupt unrelated records.
- Changing key shape on a live producer is a design decision: it can break existing per-key ordering guarantees, so prove the class in isolation first.
- Test without Docker by building Kafka's own `Cluster` and `PartitionInfo` objects; check determinism, disjoint ranges over synthetic traffic and each edge case.

## Links

- [Day 15: Custom Partitioning Logic](https://handsonkafka.substack.com/p/day-15-custom-partitioning-logic-bf9) — The lesson itself.
- [streamsocial-java-p, day 15 source](https://github.com/sysdr/streamsocial-java-p/tree/main/day15-v2-streamsocial-source/streamsocial) — The course repository with the partitioner and its seven tests (not read: from issue text)

## Packages and tools

- [Apache Kafka clients](https://kafka.apache.org/documentation/#producerconfigs) — Java producer API whose `Partitioner` interface and `Utils.murmur2` the lesson uses. · area: messaging-queues

## Worth learning next

- KafkaJS custom partitioners (`createPartitioner`) and how they compare with the Java interface.
- How changing a message key affects ordering and consumer-side state when partitions are reassigned.

## Source

- Issue on the web: https://handsonkafka.substack.com/p/day-15-custom-partitioning-logic-bf9
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0e1ffc966cc701)
