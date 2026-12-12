---
title: "Week 10: Security and Compliance"
source: "System Design Course"
date: 2026-10-18
topic: security
tags: [logging, pii, cryptography, data-privacy, kafka, audit-log]
link: "https://sdcourse.substack.com/p/week-10-security-and-compliance"
gmail_thread: "1a14e4a1e410b7f4"
---

## Summary

This course week treats logs as "a database of secrets": emails in stack traces, card numbers in debug lines and bearer tokens in request dumps, readable by anyone with dashboard, topic or backup access. It builds a Spring Boot log platform that redacts events and encrypts PII fields before they reach Kafka, enforces role-based reads with per-field reveal rights, and writes every decision to a hash-chained audit ledger that PostgreSQL refuses to modify. Retention runs per category with legal hold, a saga handles right-to-erasure requests, and compliance reports are exported with SHA-256 seals. The email covers the design rationale; the rest is on the web.

## Key takeaways

- Protect at the edge: redact and encrypt inside the ingest request so brokers, replicas, consumer lag and dead-letter topics only ever hold ciphertext. A scrubber that runs after Kafka leaves plaintext in the broker for the full retention period.
- Use AES-256-GCM with the event id and field name as associated data, so a ciphertext copied onto another row fails authentication instead of decrypting.
- Envelope encryption (data keys wrapped by a master key) makes key rotation a matter of minting a new key rather than rewriting the table.
- An HMAC blind index under a separate key gives exact-match search on encrypted fields; the accepted leak is that equal values share an index entry, and range search is refused.
- A single-writer, single-partition audit ledger is fine because audit volume is tiny compared with log volume, and one total order is what makes prev_hash chaining possible.
- Write audit records in their own transaction so a failed action can't roll back the record of that failure.
- GDPR erasure applies to logs too; bolt-on scrubbers, cron deletes and audit logs tend to conflict unless designed together.

## Links

- [Week 10: Security and Compliance](https://sdcourse.substack.com/p/week-10-security-and-compliance) — The lesson itself; the free part makes the case that logs leak secrets, argues for redaction and envelope encryption at ingest, and explains the AES-GCM, blind-index and single-writer audit-ledger choices before a paywall cuts the retention, erasure and export sections.

## Packages and tools

- [Spring Boot](https://spring.io/projects/spring-boot) — Framework for the single-jar log platform that can run against real infrastructure or fully in-process. · area: web-frameworks
- [Apache Kafka](https://kafka.apache.org/) — Log transport that should only ever see redacted, encrypted events; the audit ledger uses one partition for a total order. · area: messaging-queues
- [Redis](https://redis.io/) — One of the backing services the platform runs against. · area: databases-orms
- [PostgreSQL](https://www.postgresql.org/) — Holds the hash-chained audit ledger and refuses modifications to it. · area: databases-orms
- [Docker](https://www.docker.com/) — Optional; the platform can also run with no Docker at all. · area: devops-infra
- [Kibana](https://www.elastic.co/kibana) — Named as the typical log dashboard whose users can read every secret a log contains. · area: observability
- [Datadog Sensitive Data Scanner](https://www.datadoghq.com/product/sensitive-data-scanner/) — Cited as the same scrub-at-intake approach the lesson takes. · area: security

## Worth learning next

- Envelope encryption with AWS KMS data keys in a Node.js service
- Structured log redaction at the logger level (for example pino redact paths)
- Tamper-evident hash-chained audit tables in PostgreSQL

## Source

- Issue on the web: https://sdcourse.substack.com/p/week-10-security-and-compliance
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a14e4a1e410b7f4)
