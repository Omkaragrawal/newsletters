---
title: "Day 90: Webhooks, or Pushing Log Events at Servers You Don't Control"
source: "System Design Course"
date: 2026-12-21
topic: system-design
tags: [webhooks, kafka, retries, circuit-breaker, idempotency, hmac]
link: "https://sdcourse.substack.com/p/day-90-webhooks-or-pushing-log-events"
gmail_thread: "1a29949813f6c336"
---

## Summary

A hands-on lesson building a production webhook dispatcher (Spring Boot, Kafka, PostgreSQL, Redis) that pushes matched log events to customer endpoints. It explains why the Kafka offset commit must be decoupled from the HTTP delivery, how to make duplicates harmless, why isolation must be per endpoint, how to design a retry schedule as a promise about time, and how to sign payloads with the Standard Webhooks scheme, then covers claiming work with SKIP LOCKED, fencing tokens, alerting and where the design runs out.

## Key takeaways

- Never deliver webhooks inside the Kafka listener: with defaults of max.poll.records=500 and max.poll.interval.ms=300000, 40 events for one slow endpoint at a 10 s timeout cost 400 s, the consumer is evicted, the partition rebalances and every healthy endpoint gets duplicates. Insert one delivery row per matching subscription into Postgres, commit the offset, and let dispatchers send from the table.
- Dispatchers claim due rows with one atomic UPDATE ... WHERE id IN (SELECT ... FOR UPDATE SKIP LOCKED) that sets a 60 s lease and a random lease_token; the token is a fencing token, so a slow worker that finishes after its lease was reclaimed updates zero rows.
- Make duplicates harmless: deterministic delivery IDs (name-based UUID of endpointId:eventId) with ON CONFLICT DO NOTHING, a stable webhook-id header across retries, and a documented at-least-once contract; receivers dedupe (for example Redis SETNX). Exactly-once across an HTTP boundary you don't own is impossible.
- Isolate per endpoint: one circuit breaker and a bulkhead of 4 concurrent requests per endpoint (of 32 workers), plus Redis rate limits. When a breaker or bulkhead defers a delivery, reschedule it without counting an attempt, or the breaker silently burns the retry budget.
- Retry schedule: exponential from 30 s, capped at 6 h, 12 attempts, with equal jitter (draw from [ceiling/2, ceiling]) instead of full jitter, so the total window reliably lands at about 7.3 to 14.5 hours and customers can trust the documented downtime they can tolerate. Honour Retry-After on 429/503.
- Status rules: 410 disables the endpoint, 413 dead-letters at once, 400/401/404 still retry (receivers return 401 during botched secret rotation), redirects count as failures (also closes an SSRF hole).
- Sign id.timestamp.body with HMAC-SHA256, reject timestamps older than 5 minutes, send two signatures during a 24 h secret rotation, snapshot the payload at fan-out, and verify against the raw body before parsing.
- Don't wrap the HTTP send in @Transactional: 32 threads holding connections through 10 s calls exhaust a 20-connection pool. Alert on the age of the oldest due delivery, not error rate. One Postgres primary with SKIP LOCKED handles low thousands of deliveries per second; beyond that teams move to Kafka retry topics.

## Links

- [Day 90: Webhooks, or Pushing Log Events at Servers You Don't Control](https://sdcourse.substack.com/p/day-90-webhooks-or-pushing-log-events) — The lesson itself, read from the email, including the implementation guide and production considerations.
- [Day 90 webhook platform code](https://github.com/sysdr/sdc-java-p/tree/main/day90/webhook-platform) — The lesson's multi-module Spring Boot project: log producer, webhook dispatcher, API gateway and a demo receiver with a chaos switch, run with Docker Compose. (not read: from issue text)

## Packages and tools

- [Standard Webhooks](https://www.standardwebhooks.com/) — Spec for webhook headers and HMAC-SHA256 signing (webhook-id, webhook-timestamp, webhook-signature). · area: security
- [Resilience4j](https://github.com/resilience4j/resilience4j) — JVM resilience library for circuit breakers and bulkheads; the lesson builds its own per-endpoint registry to avoid one metrics series per breaker. · area: utilities
- [Smokescreen](https://github.com/stripe/smokescreen) — Stripe's egress proxy that refuses connections to internal addresses, closing the DNS-rebinding SSRF gap for outbound webhooks. · area: security
- [uForwarder](https://github.com/uber/uForwarder) — Uber's push proxy between Kafka and consumer services, tracking out-of-order commits and dead-lettering stalled partitions. · area: messaging-queues
- [Apache Kafka](https://kafka.apache.org/) — Event log the dispatcher consumes matched log events from. · area: messaging-queues
- [PostgreSQL](https://www.postgresql.org/) — Holds the webhook_deliveries table used as the delivery queue with FOR UPDATE SKIP LOCKED. · area: databases-orms
- [Redis](https://redis.io/) — Per-endpoint rate limits and receiver-side dedupe with SETNX. · area: databases-orms
- [Spring Boot](https://spring.io/projects/spring-boot) — Framework for the four services in the lesson. · area: web-frameworks
- [Prometheus](https://prometheus.io/) — Scrapes service metrics, including the count of open breakers. · area: observability
- [Grafana](https://grafana.com/) — Dashboard for webhook delivery lag and breaker state. · area: observability
- [Zipkin](https://zipkin.io/) — Distributed tracing for the stack. · area: observability

## Worth learning next

- Build the same dispatcher in Node.js: Kafka consumer that only writes delivery rows, a Postgres SKIP LOCKED worker pool with leases, per-endpoint breakers and signed payloads.
- Implement Standard Webhooks verification (raw body, timestamp tolerance, dual signatures during rotation) for webhooks you receive from payment providers.
- Partitioning a high-volume Postgres table by day and dropping old partitions instead of deleting rows.

## Source

- Issue on the web: https://sdcourse.substack.com/p/day-90-webhooks-or-pushing-log-events
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a29949813f6c336)
