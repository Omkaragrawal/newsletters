---
title: "Day 25: Error Handling & Poison Pills"
source: "Hands On Kafka"
date: 2026-11-03
topic: kafka-messaging
tags: [kafka, spring-kafka, error-handling, consumer, testcontainers]
link: "https://handsonkafka.substack.com/p/day-25-error-handling-and-poison-e72"
gmail_thread: "1a19fae16dfcca3b"
---

## Summary

Day 25 of the Java/Spring Boot "StreamSocial" Kafka course separates business-logic failures (a valid event the listener rejects) from true poison pills: records whose bytes can't even be deserialized. It shows why the existing retry-then-recover error handler can't see deserialization failures, wraps the JSON deserializer so those failures flow through the same handler, and adds a dead-letter topic alongside the existing recovery metrics. An integration test publishes corrupt bytes followed by a valid event to prove the consumer keeps going.

## Key takeaways

- A "poison pill" in Kafka usually means a record that fails deserialization (corrupt bytes, wrong-shape JSON), not one your business logic throws on.
- Container-level error handlers (`DefaultErrorHandler`) wrap the listener method; deserialization errors happen earlier inside the client fetch/parse step and, unhandled, can wedge the consumer.
- `ErrorHandlingDeserializer` wrapping `JsonDeserializer` catches and defers the exception so the same `DefaultErrorHandler` + `FixedBackOff(1000, 2)` + recoverer path handles both failure kinds.
- Compose recoverers: keep the existing metric/log tracker and also call `DeadLetterPublishingRecoverer` to write the raw record to `content-interactions-dlq`, so alerting signals aren't lost when a durable DLQ is added.
- DLQ topics often have fewer partitions than the source; return partition `-1` from the destination resolver so the partitioner chooses, instead of mapping the original partition number.
- Test the real thing: publish non-JSON bytes then a valid event, assert the valid event is processed and the corrupt record is readable from the DLQ by an independent consumer. Note that wrong-shape JSON may deserialize into an object with nulls, so schema validation is still needed.

## Links

- [Day 25 StreamSocial source code](https://github.com/sysdr/streamsocial-java-p/tree/main/day25-v2-streamsocial-source/streamsocial) — The lesson's companion project, with the `ErrorHandlingDeserializer` wiring, the dead-letter recoverer and the `DeadLetterQueueIT` integration test. (not read: failed)
- [Day 25 working demo video](https://www.youtube.com/watch?v=IovxfBobF_I) — A recorded run of the lesson showing corrupt bytes going to the dead-letter topic while valid events keep flowing. (not read: failed)

## Packages and tools

- [Apache Kafka](https://kafka.apache.org) — Distributed event streaming platform the whole course is built on. · area: messaging-queues
- [Spring Boot](https://spring.io/projects/spring-boot) — Java application framework the StreamSocial services run on. · area: web-frameworks
- [Spring for Apache Kafka](https://spring.io/projects/spring-kafka) — Spring's Kafka integration; supplies `ErrorHandlingDeserializer`, `JsonDeserializer`, `DefaultErrorHandler` and `DeadLetterPublishingRecoverer` used in the lesson. · area: messaging-queues
- [Jackson](https://github.com/FasterXML/jackson) — JSON library behind the JSON deserializer; wrong-shape JSON can still map to an object with nulls. · area: data-validation
- [JSON Schema](https://json-schema.org) — Schema language suggested for catching valid JSON with the wrong shape. · area: data-validation
- [Apache Maven](https://maven.apache.org) — Java build tool; the lesson builds and runs modules with `mvn`. · area: build-tooling
- [Exec Maven Plugin](https://www.mojohaus.org/exec-maven-plugin/) — Maven plugin (3.3.0) used to run the topic bootstrap class. · area: build-tooling
- [Docker](https://www.docker.com) — Container runtime used to run the local Kafka cluster and supporting services. · area: devops-infra
- [confluentinc/cp-kafka](https://hub.docker.com/r/confluentinc/cp-kafka) — Confluent's Kafka container image (7.7.1) used for the lab broker. · area: devops-infra
- [Kafka CLI tools](https://kafka.apache.org/documentation/#basic_ops) — `kafka-console-consumer` is used to read the dead-letter topic independently. · area: cli-terminal

## Worth learning next

- The equivalent pattern in Node.js (KafkaJS): safe decode wrappers, DLQ publishing and offset handling for undecodable messages.
- Schema Registry / JSON Schema validation to catch "valid JSON, wrong shape" before consumers.

## Source

- Issue on the web: https://handsonkafka.substack.com/p/day-25-error-handling-and-poison-e72
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a19fae16dfcca3b)
