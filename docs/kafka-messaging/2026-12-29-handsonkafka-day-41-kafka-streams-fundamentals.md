---
title: "Day 41: Kafka Streams Fundamentals"
source: "Hands On Kafka"
date: 2026-12-29
topic: kafka-messaging
tags: [kafka-streams, stream-processing, state-stores, rocksdb, kafka, testing]
link: "https://handsonkafka.substack.com/p/day-41-kafka-streams-fundamentals-767"
gmail_thread: "1a2c010b6fd0faf9"
---

## Summary

The first lesson of Module 5 (Stream Processing with Kafka Streams) in the StreamSocial Kafka course, Java and Spring Boot edition. It builds an EngagementScoringApp whose topology reads content-interactions, scores each event (like 1, comment 3, share 5), keeps a running total per content item in a KTable and writes it to content-engagement-scores. Along the way it explains how a Streams app differs from @KafkaListener services and Connect workers, verifies the record key against the real producer before choosing mapValues over map, and tests the topology with TopologyTestDriver because no live producer exists yet.

## Key takeaways

- Check the producer's actual key before designing a topology: because the publisher already keys by contentId, `mapValues()` keeps the key and partitioning, while `map()` would force an unneeded internal repartition topic since Streams can't assume a changed key still matches the partitioning.
- `APPLICATION_ID_CONFIG` does two jobs: it is the consumer group id that spreads partitions across app instances, and the prefix for every internal topic (changelogs, repartition topics) the topology creates.
- `groupByKey().reduce(Long::sum)` gives a KTable backed by a local RocksDB store plus a changelog topic for fault tolerance, the automatic version of the hand-built store with tombstones from Day 30.
- Only manage the topics your code names: register the explicit output topic in your topic tooling, but leave Streams' internal changelog topic to Streams, or two systems will fight over its configuration (the same rule as Debezium's self-created topic on Day 38).
- TopologyTestDriver runs the real topology in-process with no broker or Docker; `readKeyValuesToMap()` collapses a KTable-style output to each key's final value, the natural assertion for converged state (like, comment, share emits 1, 4, 9).
- An exhaustive Java switch over an enum turns a newly added interaction type into a compile error instead of a silent score of 0, which is stronger than a default branch.

## Links

- [streamsocial-java-p: day41 source](https://github.com/sysdr/streamsocial-java-p/tree/main/day41-v2-streamsocial-source) — Code for the lesson: the EngagementScoringTopology, the Streams app, TopologyTestDriver tests and the test-data generator. (not read: from issue text)

## Packages and tools

- [Kafka Streams](https://kafka.apache.org/documentation/streams/) — Stream-processing library embedded in a plain Java app; manages consumption, state stores, changelogs and output. · area: messaging-queues
- [TopologyTestDriver](https://kafka.apache.org/documentation/streams/developer-guide/testing.html) — Kafka Streams' in-process test harness for running a topology without a broker. · area: testing
- [RocksDB](https://rocksdb.org/) — Embedded key-value store behind Kafka Streams' local state stores. · area: databases-orms
- [Spring Kafka](https://spring.io/projects/spring-kafka) — @KafkaListener-based consumption used by the course's other services, contrasted with Streams. · area: messaging-queues

## Worth learning next

- KStream vs KTable vs GlobalKTable, and when a key change triggers repartitioning (the next lesson covers stateless KStream pipelines).
- State store restoration time from changelogs and standby replicas, which decides how fast a Streams instance recovers.
- Stream-processing options for Node.js services (KafkaJS consumers with external state, or a separate Streams/Flink job) for the same running-aggregate use case.

## Source

- Issue on the web: https://handsonkafka.substack.com/p/day-41-kafka-streams-fundamentals-767
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a2c010b6fd0faf9)
