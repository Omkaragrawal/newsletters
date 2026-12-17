---
title: "Day 89: logctl, the Client You Can't Redeploy"
source: "sdcourse (Java)"
date: 2026-12-15
topic: backend-apis
tags: [cli, idempotency, backoff, jitter, sse, versioning]
link: "https://sdcourse.substack.com/p/day-89-logctl-the-client-you-cant"
gmail_thread: "1a278e4d92489dc5"
---

## Summary

Day 89 of the LogStream course builds `logctl`, a picocli plus JDK HttpClient command-line client for the log platform, and treats it as a distributed-systems client: one you can't roll back once it sits on hundreds of laptops and CI images, mostly driven by scripts. It covers retries with full jitter, idempotent bulk ingest with content-derived ids, server-side time windows, version-skew gates, stable exit codes and stdout, and a resumable SSE tail, plus the JVM startup-time cost.

## Key takeaways

- Whoever retries must mint the id: derive event ids from content plus an occurrence counter (so identical lines stay distinct) and batch Idempotency-Keys from the event ids, so re-running ingest after a crash sends nothing new.
- Retry a POST only when it carries an Idempotency-Key (and treat 409 "in progress" as retryable for keyed POSTs); use full jitter `random(0, min(10s, 200ms * 2^n))` and treat Retry-After as a floor plus up to 25% jitter, or every client returns at the same instant.
- Deduplicate twice: Redis catches whole replayed batches in one round trip and may fail open; Postgres `ON CONFLICT (event_id) DO NOTHING` is the real guarantee for partial batches.
- Version skew is a protocol concern: below a minimum version return 426 and exit 7, below a recommended one add an upgrade header, and count requests by `client_version` (MAJOR.MINOR only) to know when it's safe to raise the minimum.
- Exit codes and stdout are an API: fixed exit codes, tables to a TTY, NDJSON to a pipe, warnings to stderr; send relative windows like `--since 15m` verbatim so the server's clock resolves them.
- For SSE tails, register the subscriber before backfilling from `Last-Event-ID` (duplicates possible, gaps impossible), drop repeats with an LRU, and close the stream after 45 s with no 15 s heartbeat so a dropped NAT flow doesn't hang `read()` forever.
- Validate input before the circuit breaker: Resilience4j calls the fallback on any exception, so a typo would come back as a "degraded" answer.

## Links

- [Day 89: logctl, the Client You Can't Redeploy](https://sdcourse.substack.com/p/day-89-logctl-the-client-you-cant) — The lesson itself; it has no outbound content links, and the GitHub repo link goes to a subscribe page.

### Referenced in the text

- [Exponential Backoff And Jitter (AWS Architecture Blog)](https://aws.amazon.com/blogs/architecture/exponential-backoff-and-jitter/) — Marc Brooker's 2015 post showing that retries without jitter arrive in synchronized waves. (not read: from issue text)
- [Idempotent requests (Stripe API docs)](https://docs.stripe.com/api/idempotent_requests) — The Idempotency-Key header convention the lesson copies, with keys kept at least 24 hours. (not read: from issue text)
- [Version skew policy (Kubernetes)](https://kubernetes.io/releases/version-skew-policy/) — kubectl is supported within one minor version of the API server, the model for logctl's thresholds. (not read: from issue text)

## Packages and tools

- [picocli](https://picocli.info/) — Java CLI framework used for logctl's commands · area: cli-terminal
- [Resilience4j](https://resilience4j.readme.io/) — Circuit breaker and rate limiter in the gateway · area: http-networking
- [Redis](https://redis.io/) — Batch dedupe layer, recent-event buffer and pub/sub for tails · area: databases-orms
- [PostgreSQL](https://www.postgresql.org/) — Event store with `ON CONFLICT DO NOTHING` dedupe · area: databases-orms
- [Apache Kafka](https://kafka.apache.org/) — Ingest path between producer and consumer · area: messaging-queues
- [GraalVM Native Image](https://www.graalvm.org/latest/reference-manual/native-image/) — Option to remove JVM startup time at the cost of reflection config and per-platform binaries · area: build-tooling
- [GitHub CLI (gh)](https://cli.github.com/) — Example of the TTY-aware output rule · area: cli-terminal
- [Jackson](https://github.com/FasterXML/jackson) — JSON library that adds to CLI startup time · area: utilities

## Worth learning next

- Building a Node.js CLI with the same rules (commander or oclif, TTY detection, exit codes)
- Idempotency-Key handling in an Express or Fastify API
- SSE resume with Last-Event-ID in Node.js

## Source

- Issue on the web: https://sdcourse.substack.com/p/day-89-logctl-the-client-you-cant
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a278e4d92489dc5)
