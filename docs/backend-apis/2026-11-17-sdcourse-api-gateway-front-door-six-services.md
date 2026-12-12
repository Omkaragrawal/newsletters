---
title: "Day 85: The API Gateway Problem — Putting a Front Door on Six Services"
source: "Hands On System Design (sdcourse)"
date: 2026-11-17
topic: backend-apis
tags: [api-gateway, idempotency, circuit-breaker, pagination, rfc-7807]
link: "https://sdcourse.substack.com/p/day-85-the-api-gateway-problem-putting"
gmail_thread: "1a1e8acaac59e2ff"
---

## Summary

A course instalment that puts a Spring Boot API gateway in front of a Kafka-based log platform's internal services. It treats the gateway as a seam rather than a dumb proxy: protocol translation, one response/error envelope, auth, rate limits and circuit breakers live there, so internal services can change freely. The patterns are language-agnostic and map directly to Node.js gateways.

## Key takeaways

- Keep the gateway stateless and horizontally replicated; anything it needs lives in Redis or downstream.
- Use keyset cursors encoding `(created_at, id)` with `WHERE (created_at, id) > (?, ?) ORDER BY ... LIMIT n` instead of deep OFFSET pagination.
- Require an `Idempotency-Key` on ingest POSTs, store a hash of key + body in Redis with a 24 h TTL, and replay the cached response so retries don't double-publish to Kafka.
- Give each downstream its own circuit breaker and a real fallback (last cached result flagged `stale: true`) instead of retry storms.
- Normalise all errors to RFC 7807 `application/problem+json` with a trace ID extension.
- Rate limit by API key, not IP (NAT); use count-based breaker windows for low-traffic routes; monitor the gateway's own thread-pool saturation and log idempotency-key collisions at INFO.

## Links

- [log-platform-day85 (GitHub)](https://github.com/sysdr/sdc-java-p/tree/main/day85/log-platform-day85) — The lesson's Spring Boot gateway project with start, stop, cleanup, demo-traffic, load-test and smoke-test scripts, run with Docker Compose alongside Kafka, Redis, Postgres, Prometheus and Grafana. (not read: failed)
- [Working Code Demo (YouTube)](https://www.youtube.com/watch?v=gYm9eqhN7iM) — The embedded demo video of the gateway in front of the six services. (not read: failed)
- [RFC 7807: Problem Details for HTTP APIs](https://www.rfc-editor.org/rfc/rfc7807) — The 2016 IETF standard defining a JSON "problem detail" object served as application/problem+json, so HTTP APIs can report errors in a common format instead of inventing their own; it has since been replaced by RFC 9457.

## Packages and tools

- [Spring Boot](https://spring.io/projects/spring-boot) — Java framework for the gateway and the internal services · area: web-frameworks
- [Spring Cloud Gateway](https://spring.io/projects/spring-cloud-gateway) — Reactive (WebFlux) API gateway weighed against a Spring MVC gateway · area: web-frameworks
- [Resilience4j](https://github.com/resilience4j/resilience4j) — Circuit breaker and rate limiter library, one breaker per downstream · area: utilities
- [Zuul](https://github.com/Netflix/zuul) — Netflix's gateway, cited as the older edge-service approach · area: http-networking
- [Apache Kafka](https://kafka.apache.org) — Log ingest backbone the gateway publishes to · area: messaging-queues
- [Apache ZooKeeper](https://zookeeper.apache.org) — Coordination service run with Kafka in the stack · area: devops-infra
- [Redis](https://redis.io) — Holds idempotency keys (24 h TTL) and rate-limit state so the gateway stays stateless · area: databases-orms
- [PostgreSQL](https://www.postgresql.org) — Backing store queried with keyset pagination · area: databases-orms
- [Prometheus](https://prometheus.io) — Collects gateway metrics, including its own thread-pool saturation · area: observability
- [Grafana](https://grafana.com/oss/grafana/) — Dashboards for the gateway metrics · area: observability
- [Apache Maven](https://maven.apache.org) — Builds the Java services · area: build-tooling
- [Docker](https://www.docker.com) — Runs the services · area: devops-infra
- [Docker Compose](https://docs.docker.com/compose/) — Brings up the whole stack locally · area: devops-infra
- [Swagger UI](https://swagger.io/tools/swagger-ui/) — Interactive API docs exposed by the gateway · area: web-frameworks
- [gRPC](https://grpc.io) — Internal protocol the gateway can translate to from REST · area: http-networking
- [curl](https://curl.se) — Used in the smoke tests and examples · area: cli-terminal

## Worth learning next

- Implement idempotency keys with Redis in an Express/Fastify service.
- Circuit breakers in Node.js (e.g. opossum) with cached fallbacks.

## Source

- Issue on the web: https://sdcourse.substack.com/p/day-85-the-api-gateway-problem-putting
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a1e8acaac59e2ff)
