---
title: "Day 27: Avro Serialization & Schema Registry"
source: "Hands On Kafka"
date: 2026-11-10
topic: kafka-messaging
tags: [kafka, avro, schema-registry, schema-evolution, spring-boot]
link: "https://handsonkafka.substack.com/p/day-27-avro-serialization-and-schema"
gmail_thread: "1a1c3b9cc8a79d92"
---

## Summary
Day 27 of the StreamSocial course adds Confluent Schema Registry and Avro serialization to the Spring Boot Kafka project. After checking the real codebase, the author reframes the work honestly: the producer side is a brand-new Avro-native publish capability, while the true zero-downtime story is on the consumer side, where a new Avro listener runs in its own consumer group on a new topic beside the unchanged JSON listener. The lesson also tests schema evolution, confirming that adding an optional field is accepted and changing a field's type is rejected.

## Key takeaways
- Avro binary records cannot be read without the writer's schema; each record carries a schema ID that consumers resolve via Schema Registry.
- A .avsc file compiled by avro-maven-plugin generates typed classes; timestamps use the timestamp-millis logical type (epoch millis), unlike ISO strings in JSON Schema.
- Real zero-downtime migrations usually run the new path alongside the old one (separate topic and consumer group), then retire the old path later.
- Adding a field with a null default is backward compatible; changing an existing field's type is not.
- MockSchemaRegistryClient lets you test registration and compatibility rules in unit tests without a running registry.
- Check the actual state of the code before designing a migration; assumptions from the plan were wrong in two places.

## Links

- [Day 27 StreamSocial source code](https://github.com/sysdr/streamsocial-java-p/tree/main/day27-v2-streamsocial-source/streamsocial) — The lesson's companion project, with the `.avsc` schema, the Avro producer and the new Avro listener that runs beside the existing JSON consumer. (not read: failed)
- [Day 27 working demo video](https://www.youtube.com/watch?v=Zk6QU-pe0OU) — A recorded walkthrough of producing and consuming Avro records through Schema Registry and running the evolution tests. (not read: failed)

## Packages and tools

- [Apache Kafka](https://kafka.apache.org) — Distributed event streaming platform the whole course is built on. · area: messaging-queues
- [Confluent Schema Registry](https://github.com/confluentinc/schema-registry) — Stores Avro, Protobuf and JSON schemas for Kafka topics and enforces compatibility rules when new versions are registered; the lesson uses its `KafkaAvroSerializer` and `MockSchemaRegistryClient`. · area: data-validation
- [Apache Avro](https://avro.apache.org) — Compact binary serialization format with schemas and reader/writer schema resolution. · area: data-validation
- [avro-maven-plugin](https://mvnrepository.com/artifact/org.apache.avro/avro-maven-plugin) — Maven plugin that compiles `.avsc` files into typed Java classes. · area: build-tooling
- [Protocol Buffers](https://protobuf.dev) — Google's schema-based binary serialization format, mentioned as the alternative to Avro. · area: data-validation
- [protobuf-maven-plugin](https://mvnrepository.com/artifact/org.xolstice.maven.plugins/protobuf-maven-plugin) — Maven plugin that compiles `.proto` files, mentioned alongside the Avro plugin. · area: build-tooling
- [JSON Schema](https://json-schema.org) — Schema language used for the JSON events in the earlier lesson. · area: data-validation
- [Spring Boot](https://spring.io/projects/spring-boot) — Java application framework the StreamSocial services run on. · area: web-frameworks
- [Apache Maven](https://maven.apache.org) — Java build tool; the lesson builds and runs modules with `mvn`. · area: build-tooling
- [Exec Maven Plugin](https://www.mojohaus.org/exec-maven-plugin/) — Maven plugin used to run helper classes from the command line. · area: build-tooling
- [Testcontainers](https://testcontainers.com) — Starts real Kafka and registry containers for the integration tests. · area: testing
- [Docker](https://www.docker.com) — Container runtime used to run the local Kafka cluster and supporting services. · area: devops-infra
- [Docker Compose](https://docs.docker.com/compose/) — Multi-container definitions used to start the local lab environment. · area: devops-infra
- [curl](https://curl.se) — Command-line HTTP client used in the lesson's step-by-step checks. · area: cli-terminal

## Worth learning next
- Use Schema Registry with Avro from Node.js (for example @kafkajs/confluent-schema-registry) and test a backward-compatible field addition.
- Learn the registry's compatibility modes (backward, forward, full) and which one fits your consumers' deploy order.

## Source

- Issue on the web: https://handsonkafka.substack.com/p/day-27-avro-serialization-and-schema
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a1c3b9cc8a79d92)
