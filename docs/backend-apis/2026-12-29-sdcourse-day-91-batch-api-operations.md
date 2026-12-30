---
title: "Day 91: Batch API Operations"
source: "System Design Course"
date: 2026-12-29
topic: backend-apis
tags: [api-design, batching, idempotency, backpressure, kafka]
link: "https://sdcourse.substack.com/p/day-91-batch-api-operations"
gmail_thread: "1a2c116a6c8f5f3c"
---

## Summary

Day 91 of the hands-on log-platform course (Java, Spring, Kafka, Redis, PostgreSQL) adds batch endpoints to the ingestion gateway: a batch write of up to 1,000 events or 5 MB with per-item results in PARTIAL or ATOMIC mode, and a batch get of up to 500 ids in two round trips. It explains why per-request overhead dominates small log payloads and walks through five design decisions: partial success and status codes, opt-in atomicity with Kafka transactions, two layers of idempotency, visible backpressure, and degrading to "deferred" via a Redis spillover. The email stops partway through the lesson; the implementation details are in the full post.

## Key takeaways

- Count the fixed cost per request (TLS, auth, idempotency lookup, a thread, a downstream hop): 20,000 single-log requests a second move only about 5 MB, so batching 100 events gives each 1% of that overhead and cuts request count 100 to 1,000 times. Copying Datadog's intake limits (5 MB uncompressed, 1 MB per log, 1,000 entries) means existing shippers already split to them.
- Partial success is the norm (Kinesis PutRecords' FailedRecordCount, DynamoDB's UnprocessedItems, Elasticsearch `_bulk` with `errors: true`): the envelope succeeds and items fail individually, so clients must read the body. The lesson returns 200 for clean, 207 for mixed, 422 when nothing was valid and 503 when Kafka failed; 207 mainly helps operations, because load-balancer logs see status codes.
- Make atomicity opt-in: ATOMIC validates everything first (siblings come back ABORTED), then publishes in a Kafka transaction read with `isolation.level=read_committed`. Transactions add coordinator round trips and make read_committed consumers wait at the last stable offset, so give PARTIAL its own non-transactional producer factory instead of taxing every request.
- Two idempotency layers solve two failures: per-event `eventId` dedup in PostgreSQL (`ON CONFLICT DO NOTHING`) makes redeliveries and retries harmless, while a batch-level Idempotency-Key returns the same per-item response after a dropped connection. Fingerprint the body with SHA-256 and reject a reused key with a different payload (422), as Stripe does, or a client bug silently drops data.
- Make backpressure visible: a bulkhead of 32 in-flight batches with a 50 ms wait, then 429 with `Retry-After: 1`. Configure the circuit breaker to ignore the bulkhead-full exception, or an ordinary spike opens the breaker and spills healthy traffic.
- Degrade to "deferred", not "error": with the breaker open, park batches in a bounded Redis list and return 202 DEFERRED, then drain at a capped rate (20 batches per 5-second tick); replaying the whole backlog at a just-recovered producer turns one outage into two.
- Batch reads resolve up to 500 ids with one Redis `MGET` and one PostgreSQL `= ANY(?)`; the consumer side turns each 500-record Kafka poll into one multi-row `INSERT ... ON CONFLICT DO NOTHING`.

## Links

- [Day 91: Batch API Operations](https://sdcourse.substack.com/p/day-91-batch-api-operations) — The full lesson with code; it builds on the Day 85 gateway and the previous day's API. The email has no other content links. (not read: from issue text)

## Packages and tools

- [Apache Kafka](https://kafka.apache.org/) — Event backbone; transactions plus read_committed back the ATOMIC batch mode. · area: messaging-queues
- [Redis](https://redis.io/) — Idempotency lookups, MGET for batch reads and a bounded spillover list while the breaker is open. · area: databases-orms
- [PostgreSQL](https://www.postgresql.org/) — Event store with eventId dedup via ON CONFLICT DO NOTHING and multi-row inserts. · area: databases-orms
- [Fluent Bit](https://fluentbit.io/) — Log shipper that buffers locally and flushes in chunks. · area: observability
- [Vector](https://vector.dev/) — Observability data pipeline that batches log delivery. · area: observability
- [Filebeat](https://www.elastic.co/beats/filebeat) — Elastic's log shipper, another chunked sender. · area: observability

## Worth learning next

- Build a batch endpoint in a Node.js service with per-item results, a batch Idempotency-Key with body fingerprint, and a bulkhead returning 429.
- Kafka transactions and read_committed: last stable offset and the latency cost on consumers.
- Circuit-breaker configuration: which exceptions should and shouldn't count as failures.

## Source

- Issue on the web: https://sdcourse.substack.com/p/day-91-batch-api-operations
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a2c116a6c8f5f3c)
