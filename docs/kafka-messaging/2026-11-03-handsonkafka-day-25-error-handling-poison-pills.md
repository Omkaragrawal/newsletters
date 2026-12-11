---
title: "Day 25: Error Handling & Poison Pills"
source: "Hands On Kafka"
date: 2026-11-03
topic: kafka-messaging
tags: [kafka, spring-kafka, error-handling, consumer, testcontainers]
link: "https://handsonkafka.substack.com/p/day-25-error-handling-and-poison-e72"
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

## Worth learning next

- The equivalent pattern in Node.js (KafkaJS): safe decode wrappers, DLQ publishing and offset handling for undecodable messages.
- Schema Registry / JSON Schema validation to catch "valid JSON, wrong shape" before consumers.
