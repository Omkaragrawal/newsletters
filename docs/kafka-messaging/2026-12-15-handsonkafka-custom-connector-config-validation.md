---
title: "Day 37: Custom Connector Development"
source: "Hands On Kafka"
date: 2026-12-15
topic: kafka-messaging
tags: [kafka, kafka-connect, webhooks, java]
link: "https://handsonkafka.substack.com/p/day-37-custom-connector-development-d93"
gmail_thread: "1a277f7fef79aaca"
---

## Summary

Day 37 of the StreamSocial course builds a skeleton webhook source connector for Kafka Connect, focused on proper config validation rather than a working HTTP receiver. It shows the limits of per-key `ConfigDef` validators, overrides `Connector.validate()` for cross-field and semantic checks on top of them, reads the connector version from the jar manifest, and tests the task's queue-draining `poll()` without any server running. The same validation is then proven against a running Connect cluster through the REST validate endpoint.

## Key takeaways

- Override `Connector.validate()` by calling `super.validate()` first (so `ConfigDef`'s per-key checks still run) and then attach extra errors to the specific field with `ConfigValue.addErrorMessage()`, so several problems are reported together, each on its own field.
- `ConfigDef` validators check one field's shape (type, `Range.between(1, 65535)`); rules like "path must start with /" or "secret at least 16 characters" need the `validate()` override.
- Read `version()` from the jar manifest (`Implementation-Version` from `${project.version}`, via `getClass().getPackage().getImplementationVersion()`) so the reported version can't drift from the build; fall back to "unknown" in unit tests.
- A webhook source binds one port, so `taskConfigs()` always returns a single task.
- `PUT /connector-plugins/<class>/config/validate` on the Connect REST API checks a config without registering or starting a connector.
- Test the task by offering payloads to its internal queue directly, standing in for the HTTP receiver.

## Links

- [streamsocial-java-p, day37-v2-streamsocial-source (GitHub)](https://github.com/sysdr/streamsocial-java-p/tree/main/day37-v2-streamsocial-source) — The lesson's code: the webhook connector, its validation tests and the cluster validation script. (not read: from issue text)

## Packages and tools

- [Kafka Connect](https://kafka.apache.org/documentation/#connect) — Kafka's framework for source and sink connectors, with a REST API for config validation · area: messaging-queues
- [Apache Maven](https://maven.apache.org/) — Java build tool used to build the shaded connector jar and run tests · area: build-tooling
- [Debezium](https://debezium.io/) — Log-based CDC connectors, the topic of the next lesson · area: messaging-queues

## Worth learning next

- Kafka Connect REST API (validate, status, restart) for operating connectors
- Debezium CDC from Postgres into Kafka
- Verifying webhook HMAC signatures in a Node.js receiver

## Source

- Issue on the web: https://handsonkafka.substack.com/p/day-37-custom-connector-development-d93
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a277f7fef79aaca)
