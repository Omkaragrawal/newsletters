---
title: "Day 29: Schema Evolution Strategies"
source: "Hands On Kafka"
date: 2026-11-17
topic: kafka-messaging
tags: [kafka, schema-registry, avro, schema-evolution]
link: "https://handsonkafka.substack.com/p/day-29-schema-evolution-strategies-2a2"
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

## Worth learning next

- Choosing compatibility modes per topic when producers and consumers deploy independently.
- Schema Registry with Node.js clients (e.g. `@kafkajs/confluent-schema-registry`).
