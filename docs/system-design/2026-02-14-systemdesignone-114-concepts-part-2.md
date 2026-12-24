---
title: "I struggled with system design until I learned these 114 concepts"
source: "System Design One"
date: 2026-02-14
topic: system-design
tags: [websockets, api-gateway, caching, reverse-proxy, networking, system-design-fundamentals]
link: "https://newsletter.systemdesign.one/p/system-design-core-concepts"
gmail_thread: "19c5cf4d78914e08"
---

## Summary

Part 2 of a paid three-part series that explains core distributed-systems concepts, each with a plain definition, an analogy, the trade-off and when it matters. The free email covers only the first seven of the part's 38 concepts: WebSockets, API gateways, distributed caches, cache eviction policies, forward versus reverse proxies, HTTP versus HTTPS and TCP versus UDP. The rest of the list (consensus, Raft and Paxos, quorum, gossip, logical and vector clocks, two-phase commit, sagas, the outbox pattern, CDC, delivery semantics, long polling, SSE and more) sits behind the paywall.

## Key takeaways

- WebSockets give a long-lived, full-duplex TCP connection after an HTTP upgrade, but each connection holds server resources and makes load balancing stateful, so use them only for real push needs (chat, live scores, collaborative editing), not plain request-response.
- An API gateway centralises routing, auth and rate limiting for microservices at the cost of an extra hop and a possible single point of failure, so it must run redundantly and scale on its own.
- Start with one cache server and move to a distributed cache (keys spread by consistent hashing, as in Redis Cluster) only when memory, traffic or availability limits force it; rebalancing causes misses and adds operational load.
- LRU suits general reuse but is hurt by one-off scans, LFU suits long-lived hot keys but adapts slowly, and most systems pair TTL with LRU or LFU.
- A forward proxy acts for clients (filtering, privacy); a reverse proxy fronts servers (load balancing, TLS termination, caching) and is invisible to clients.
- TCP buys reliability and ordering with handshakes, retransmits and head-of-line blocking; UDP trades those for low latency, and DNS uses UDP but falls back to TCP for large responses.

## Packages and tools

- [Redis](https://github.com/redis/redis) — In-memory data store; Redis Cluster shards keys across nodes for a distributed cache. · area: databases-orms
- [Memcached](https://github.com/memcached/memcached) — Simple distributed in-memory key-value cache. · area: databases-orms
- [Nginx](https://github.com/nginx/nginx) — Web server and reverse proxy used for load balancing and TLS termination. · area: http-networking
- [HAProxy](https://github.com/haproxy/haproxy) — High-performance TCP/HTTP load balancer and reverse proxy. · area: http-networking

## Worth learning next

- Scaling WebSocket servers in Node.js behind a load balancer (sticky sessions, Redis pub/sub fan-out).
- The paywalled half of the list: Raft, quorum reads/writes, the outbox pattern and sagas, which tie directly into Kafka-based services.

## Source

- Issue on the web: https://newsletter.systemdesign.one/p/system-design-core-concepts
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19c5cf4d78914e08)
