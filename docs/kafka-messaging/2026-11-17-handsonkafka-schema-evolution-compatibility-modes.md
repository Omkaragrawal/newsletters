---
title: "Day 29: Schema Evolution Strategies"
source: "Hands On Kafka"
date: 2026-11-17
topic: kafka-messaging
tags: [kafka, schema-registry, avro, schema-evolution]
link: "https://handsonkafka.substack.com/p/day-29-schema-evolution-strategies-2a2"
gmail_thread: "1a1e7c596673e72a"
---

## Summary

A Kafka course lesson that tests all three Schema Registry compatibility modes (BACKWARD, FORWARD, FULL) against the same Avro schema changes, and separates two often-conflated things: the registry's registration-time compatibility policy and Avro's runtime reader/writer schema resolution. Tests serialise real records with one schema and read them with another to show which consumers actually survive.

## Key takeaways

- BACKWARD: a new-schema reader can read old data. FORWARD: an old-schema reader can read new data. FULL: both.
- Adding a required field with no default passes FORWARD but fails BACKWARD and FULL; a nullable field with a `null` default passes all three.
- Removing a field without a default is the mirror case: BACKWARD passes, FORWARD fails.
- Compatibility mode is a gate on registering new schema versions; Avro's resolution runs on every read and never consults the registry.
- Old readers simply ignore fields they don't know; new readers need a default for fields missing in old data, otherwise deserialisation throws.
- Test evolution with `GenericDatumReader(writerSchema, readerSchema)` against real bytes, not just boolean compatibility checks.

## Links

- [Day 29 StreamSocial source code](https://github.com/sysdr/streamsocial-java-p/tree/main/day29-v2-streamsocial-source/streamsocial) — The lesson's companion project, with the `UserActionEvent` schema versions and the tests that check each compatibility mode against real serialized bytes. (not read: failed)
- [Day 29 working demo video](https://www.youtube.com/watch?v=fgcyOaPRVVo) — A recorded run of the BACKWARD, FORWARD and FULL compatibility tests. (not read: failed)

## Packages and tools

- [Apache Kafka](https://kafka.apache.org) — Distributed event streaming platform the whole course is built on. · area: messaging-queues
- [Confluent Schema Registry](https://github.com/confluentinc/schema-registry) — Stores Avro, Protobuf and JSON schemas for Kafka topics and enforces compatibility rules when new versions are registered. · area: data-validation
- [Apache Avro](https://avro.apache.org) — Binary serialization format; `GenericDatumReader(writerSchema, readerSchema)` performs the read-time schema resolution the lesson tests. · area: data-validation
- [Protocol Buffers](https://protobuf.dev) — Google's schema-based binary serialization format, mentioned as the alternative to Avro. · area: data-validation
- [Spring Boot](https://spring.io/projects/spring-boot) — Java application framework the StreamSocial services run on. · area: web-frameworks
- [Apache Maven](https://maven.apache.org) — Java build tool; the lesson builds and runs modules with `mvn`. · area: build-tooling
- [Docker](https://www.docker.com) — Container runtime used to run the local Kafka cluster and supporting services. · area: devops-infra
- [AssertJ](https://assertj.github.io/doc/) — Fluent Java assertion library behind `assertThatThrownBy` in the tests. · area: testing

## Worth learning next

- Choosing compatibility modes per topic when producers and consumers deploy independently.
- Schema Registry with Node.js clients (e.g. `@kafkajs/confluent-schema-registry`).

## Source

- Issue on the web: https://handsonkafka.substack.com/p/day-29-schema-evolution-strategies-2a2
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a1e7c596673e72a)
