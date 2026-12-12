---
title: "EP234: Docker vs Kubernetes"
source: "ByteByteGo"
date: 2026-11-21
topic: docker-containers
tags: [docker, kubernetes, redis, distributed-systems, llm-models]
link: "https://blog.bytebytego.com/p/ep234-docker-vs-kubernetes"
gmail_thread: "1a1fef661469cbcf"
---

## Summary

A weekly system design refresher covering Docker vs Kubernetes, the request path inside Redis, open-weight vs closed LLMs, how text watermarking of LLM output can work, and nine core distributed systems patterns. Each section is a short explainer.

## Key takeaways

- Docker packages an app with its runtime and config into an image and runs containers, typically on one host (Compose for multi-container); Kubernetes orchestrates containers across many machines with scaling, self-healing, rollouts and traffic distribution.
- Redis request path: RESP decode, validate and auth-check, command-table lookup, single-threaded sequential execution on in-memory dictionaries, TTLs stored separately with lazy plus active expiry, persistence via AOF (write log) or RDB (snapshots), replication, and eviction at the memory limit.
- Open weights vs closed APIs trade off fine-tuning, version pinning (vendors retire snapshots), transparency, deployment targets, licensing and cost; self-hosting only wins at high volume after ops overhead.
- Text watermarking: a keyed function over the secret key plus preceding tokens restricts which candidate tokens are valid; detection counts the match rate across the text.
- Distributed patterns to know: replication, sharding, consistent hashing, pub/sub, circuit breaker, retry with backoff, leader election, quorum reads/writes, saga with compensating actions.

## Links

- [EP234: Docker vs Kubernetes](https://blog.bytebytego.com/p/ep234-docker-vs-kubernetes) — The issue itself; its five explainers are diagrams with short text and it carries no outbound reference links apart from sponsor slots. It covers Docker vs Kubernetes, the steps a Redis command goes through, seven trade-offs between open-weight and closed models, the author's reading of how Claude's planned text watermark could work, and nine distributed systems patterns.

## Packages and tools

- [Docker](https://www.docker.com) — Builds container images that bundle code, libraries, runtime and config, and runs them as containers on one host. · area: devops-infra
- [Docker Compose](https://docs.docker.com/compose/) — Defines and runs several containers together on a single host. · area: devops-infra
- [Kubernetes](https://kubernetes.io) — Orchestrates containers across many machines with scaling, self-healing, rollouts and traffic distribution. · area: devops-infra
- [Redis](https://redis.io) — In-memory data store; the issue walks through RESP decoding, the command table, single-threaded execution, TTL expiry, AOF/RDB persistence, replication and eviction. · area: databases-orms
- [Claude](https://www.anthropic.com/claude) — Anthropic's model family; the issue explains how a keyed watermark on its generated text could be applied and detected. · area: ai-llm

## Worth learning next

- Redis persistence trade-offs (AOF fsync policies vs RDB) for a Node.js cache or queue backend.
- Implementing circuit breakers and retries with backoff in Node.js services.

## Source

- Issue on the web: https://blog.bytebytego.com/p/ep234-docker-vs-kubernetes
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a1fef661469cbcf)
