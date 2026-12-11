---
title: "Week 10: Security and Compliance"
source: "System Design Course"
date: 2026-10-18
topic: security
tags: [logging, pii, cryptography, data-privacy, kafka, audit-log]
link: "https://sdcourse.substack.com/p/week-10-security-and-compliance"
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

## Worth learning next

- Envelope encryption with AWS KMS data keys in a Node.js service
- Structured log redaction at the logger level (for example pino redact paths)
- Tamper-evident hash-chained audit tables in PostgreSQL
