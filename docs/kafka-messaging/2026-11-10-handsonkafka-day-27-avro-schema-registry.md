---
title: "Day 27: Avro Serialization & Schema Registry"
source: "Hands On Kafka"
date: 2026-11-10
topic: kafka-messaging
tags: [kafka, avro, schema-registry, schema-evolution, spring-boot]
link: "https://handsonkafka.substack.com/p/day-27-avro-serialization-and-schema"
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

## Worth learning next
- Use Schema Registry with Avro from Node.js (for example @kafkajs/confluent-schema-registry) and test a backward-compatible field addition.
- Learn the registry's compatibility modes (backward, forward, full) and which one fits your consumers' deploy order.
