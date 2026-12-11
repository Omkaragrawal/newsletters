---
title: "EP234: Docker vs Kubernetes"
source: "ByteByteGo"
date: 2026-11-21
topic: docker-containers
tags: [docker, kubernetes, redis, distributed-systems, llm-models]
link: "https://blog.bytebytego.com/p/ep234-docker-vs-kubernetes"
---

## Summary

A weekly system design refresher covering Docker vs Kubernetes, the request path inside Redis, open-weight vs closed LLMs, how text watermarking of LLM output can work, and nine core distributed systems patterns. Each section is a short explainer.

## Key takeaways

- Docker packages an app with its runtime and config into an image and runs containers, typically on one host (Compose for multi-container); Kubernetes orchestrates containers across many machines with scaling, self-healing, rollouts and traffic distribution.
- Redis request path: RESP decode, validate and auth-check, command-table lookup, single-threaded sequential execution on in-memory dictionaries, TTLs stored separately with lazy plus active expiry, persistence via AOF (write log) or RDB (snapshots), replication, and eviction at the memory limit.
- Open weights vs closed APIs trade off fine-tuning, version pinning (vendors retire snapshots), transparency, deployment targets, licensing and cost; self-hosting only wins at high volume after ops overhead.
- Text watermarking: a keyed function over the secret key plus preceding tokens restricts which candidate tokens are valid; detection counts the match rate across the text.
- Distributed patterns to know: replication, sharding, consistent hashing, pub/sub, circuit breaker, retry with backoff, leader election, quorum reads/writes, saga with compensating actions.

## Worth learning next

- Redis persistence trade-offs (AOF fsync policies vs RDB) for a Node.js cache or queue backend.
- Implementing circuit breakers and retries with backoff in Node.js services.
