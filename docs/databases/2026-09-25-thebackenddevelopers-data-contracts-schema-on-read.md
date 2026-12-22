---
title: "Data Contracts in Motion: Schema-on-Read's Quiet Coup"
source: "The Backend Developers"
date: 2026-09-25
topic: databases
tags: [data-contracts, schema-evolution, data-validation, event-driven, data-pipelines]
link: "https://thebackenddevelopers.substack.com/p/data-contracts-in-motion-schema-on"
gmail_thread: "1a0d76b2e04dcf5e"
---

## Summary

A piece on how cheap object storage and query-time engines let schema-on-read beat schema-on-write for agility, and why that leaves data quality to chance. The fix it argues for is data contracts: versioned, machine-readable agreements between an event producer and its consumers that cover shape, meaning, freshness and completeness SLOs, enforced at the publishing boundary. A Python example validates an `order.created` event with JSON Schema before it is sent to a broker.

## Key takeaways

- A data contract governs the interface, not internal storage: producers may change internals freely but published events must match the agreed schema.
- Contracts carry more than shape: semantics (what `CANCELLED` means), SLOs such as "produced within 30 minutes", "99.9% complete", "nulls in field X under 5%", plus a versioning and deprecation policy.
- Enforce on the producer side and in CI: validate outgoing events and fail the build or reject the message, so consumers stop cleaning data downstream.
- `additionalProperties: false` and strict types catch drift such as an amount sent as a string or a leaked internal field.
- Pure schema-on-read without contracts ends with the same field typed differently across tables and analysts rebuilding their own metrics.
- Tools in this space: Confluent Schema Registry (Avro/Protobuf/JSON Schema with compatibility modes), dbt tests, Great Expectations, and the Open Data Contract Standard YAML spec.

## Links

- [Data Contracts in Motion: Schema-on-Read's Quiet Coup](https://thebackenddevelopers.substack.com/p/data-contracts-in-motion-schema-on) — The post itself; no reference links in the email.

## Packages and tools

- [jsonschema](https://pypi.org/project/jsonschema/) — Python JSON Schema validator used for producer-side checks. · area: data-validation
- [Confluent Schema Registry](https://docs.confluent.io/platform/current/schema-registry/index.html) — Registry that enforces schema compatibility for Kafka messages. · area: messaging-queues
- [Great Expectations](https://greatexpectations.io/) — Data quality tests as code. · area: testing
- [dbt](https://www.getdbt.com/) — SQL transformation tool whose tests act as read-side contracts. · area: databases-orms

## Worth learning next

- Validating outbound Kafka events in Node.js with Ajv or Zod before producing.
- Schema registry compatibility modes (backward, forward, full) and how to evolve an event safely.

## Source

- Issue on the web: https://thebackenddevelopers.substack.com/p/data-contracts-in-motion-schema-on
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0d76b2e04dcf5e)
