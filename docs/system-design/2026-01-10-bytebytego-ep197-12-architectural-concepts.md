---
title: "EP197: 12 Architectural Concepts Developers Should Know"
source: "ByteByteGo"
date: 2026-01-10
topic: system-design
tags: [rate-limiting, leader-election, load-balancing, consistent-hashing, video-streaming, interview-prep]
link: "https://blog.bytebytego.com/p/ep197-12-architectural-concepts-developers"
gmail_thread: "19ba8c29a1cfefe8"
---

## Summary

A weekly ByteByteGo refresher with five short explainers: twelve building blocks of distributed systems (load balancing, caching, CDN, queues, pub/sub, API gateway, circuit breaker, service discovery, sharding, rate limiting, consistent hashing, autoscaling), a list of developer tool categories for 2026, five rate-limiting algorithms, the pipeline behind live video streaming, and five leader election algorithms used by databases. It is a revision sheet rather than a deep dive.

## Key takeaways

- Five rate limiters trade accuracy for memory: fixed window counts per time bucket (cheap, bursty at edges); sliding window log stores every timestamp (exact, memory-heavy); sliding window counter weights the previous window's count (close to exact, cheap); token bucket refills tokens at a steady rate and allows bursts up to bucket size; leaky bucket queues requests and drains at a fixed rate (smooth output, adds delay).
- A good rate limiter is judged on accuracy, predictability, fairness and low overhead, and real systems give up one to get another.
- Live streaming pipeline: capture, encode (for example H.264), cut into segments of a few seconds, transcode into several bitrates for adaptive bitrate streaming, push to CDN edges, decode on the player, and store for replay; RTMP is typical for ingest, HLS and DASH for delivery.
- Leader election options: Bully (highest ID wins), Ring (IDs passed around a logical ring), Paxos (quorum of acceptors), Raft (followers time out, become candidates and need a majority vote), and ZooKeeper's approach (lowest ephemeral sequential znode is leader).
- Circuit breakers stop calls to a downstream once failures cross a threshold; consistent hashing limits data movement when nodes join or leave; service discovery tracks live instances so callers find them dynamically.

## Packages and tools

- [Playwright](https://playwright.dev/) — Browser end-to-end testing framework, listed among testing tools. · area: testing
- [Cypress](https://www.cypress.io/) — Front-end end-to-end testing tool, listed among testing tools. · area: testing
- [Postman](https://www.postman.com/) — API testing and collaboration tool, listed under API testing. · area: testing
- [Hoppscotch](https://hoppscotch.io/) — Open-source API testing client, listed under API testing. · area: testing
- [Insomnia](https://insomnia.rest/) — API client for testing REST and GraphQL, listed under API testing. · area: testing
- [GitHub Actions](https://github.com/features/actions) — CI/CD service, listed with Jenkins, CircleCI and Travis CI. · area: devops-infra
- [Podman](https://podman.io/) — Daemonless container engine, listed with Docker and containerd. · area: devops-infra
- [Rancher](https://www.rancher.com/) — Kubernetes cluster management platform, listed under orchestration. · area: devops-infra
- [Claude Code](https://www.anthropic.com/claude-code) — Terminal coding agent, listed among AI developer tools with Cursor, Copilot and Qodo. · area: ai-llm
- [Cursor](https://cursor.com/) — AI-first code editor, listed under editors and AI tools. · area: ai-llm
- [Apache ZooKeeper](https://zookeeper.apache.org/) — Coordination service whose ephemeral sequential znodes are used for leader election. · area: devops-infra

## Worth learning next

- Implement a token bucket and a sliding window counter rate limiter in Node.js backed by Redis (Lua script for atomicity) and compare their behaviour under bursts.
- Read the Raft paper's leader election section and relate it to how Kafka's KRaft controller elects a leader.

## Source

- Issue on the web: https://blog.bytebytego.com/p/ep197-12-architectural-concepts-developers
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19ba8c29a1cfefe8)
