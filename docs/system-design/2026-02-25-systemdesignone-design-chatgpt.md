---
title: "System Design Interview: Design ChatGPT"
source: "System Design One"
date: 2026-02-25
topic: system-design
tags: [system-design-interview, capacity-estimation, sse, streaming, postgresql, llm-serving]
link: "https://newsletter.systemdesign.one/p/chatgpt-system-design"
gmail_thread: "19c95db714d5fca0"
---

## Summary

A guest post that designs a ChatGPT-like chat system at real scale (about 1 billion weekly users and 2.5 billion prompts a day) as a senior-level interview walkthrough. It goes through clarifying questions, the frontend streaming choice, functional and non-functional requirements, capacity estimates, and a high-level architecture with microservices, a single-primary PostgreSQL with many read replicas, Redis, a self-hosted GPU fleet and six regions. The email stops before the message-flow, cost and further-scaling sections, which are paywalled.

## Key takeaways

- Stream with Server-Sent Events, not WebSockets: one-way server-to-client is enough for token streaming, SSE runs over plain HTTP, and the browser's EventSource reconnects automatically; WebSockets only pay off for bidirectional features.
- The streamed response travels back over the same long-lived HTTP connection (browser → load balancer → API gateway → message service), so the system must hold millions of open connections: about 20M concurrent at peak and ~6 Gbps outbound.
- Back-of-envelope numbers: 200M DAU × 12.5 exchanges × 600 bytes ≈ 1.5 TB/day, ~550 TB in year one, ~69k messages/s at peak if 20% of traffic lands in 2 hours; that rules out a single database instance for storage.
- Chat is read-heavy (user, quota, conversation metadata, recent messages, rate limits and flags are read per prompt, while only a few writes happen), which is why one PostgreSQL primary with 20+ read replicas across regions can work without sharding, at the cost of a single-writer bottleneck.
- Split a "dumb" load balancer (spreads connections) from a "smart" API gateway (routes by path to auth, conversation, message, rate-limit, moderation and LLM-gateway services).
- At this volume, API inference would cost about $159M/month versus about $52M/month self-hosting on ~17,500 H100s (67% cheaper) but with roughly $525M upfront; rate limit on both requests and tokens.

## Links

- [System Design Interview: Design ChatGPT](https://newsletter.systemdesign.one/p/chatgpt-system-design) — The post itself, read from the email; the guest author's profile, YouTube channel and diagram-tool links were tracking redirects and are omitted.

## Packages and tools

- [PostgreSQL](https://www.postgresql.org) — Single-primary relational store with many read replicas for users, conversations and messages. · area: databases-orms
- [Redis](https://redis.io) — Cluster for rate-limit state, conversation cache and response cache. · area: databases-orms
- [React](https://react.dev) — Frontend UI library for the chat client. · area: frontend-ui
- [Zustand](https://www.npmjs.com/package/zustand) — Small state-management library suggested for conversation state. · area: frontend-ui
- [Eraser](https://www.eraser.io) — Diagramming tool used for the post's block diagrams. · area: utilities

## Worth learning next

- Implement SSE token streaming in Node.js (Express or Fastify) with backpressure, heartbeats and client reconnection via Last-Event-ID.
- Token-based rate limiting with Redis (sliding window or token bucket counting tokens, not just requests).
- Read-replica routing and replication lag handling in PostgreSQL for read-heavy workloads.

## Source

- Issue on the web: https://newsletter.systemdesign.one/p/chatgpt-system-design
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19c95db714d5fca0)
