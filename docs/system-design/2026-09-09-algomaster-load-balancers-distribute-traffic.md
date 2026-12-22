---
title: "How Load Balancers Actually Distribute Traffic"
source: "AlgoMaster (Ashish Pratap Singh)"
date: 2026-09-09
topic: system-design
tags: [load-balancing, consistent-hashing, scalability, system-design-interview]
link: "https://blog.algomaster.io/p/how-load-balancers-actually-distribute-traffic"
gmail_thread: "1a0861dbf9dd0d72"
---

## Summary

A clear walkthrough of eight load-balancing algorithms, each with pseudocode, what signal it uses, and its limitation: round robin, weighted round robin, least connections, weighted least connections, least response time, power of two choices, IP hash and consistent hashing (with virtual nodes). It ends with rules of thumb for choosing one.

## Key takeaways

- Round robin (the default in NGINX and HAProxy) is enough for identical servers handling short, similar requests; weighted round robin adds capacity differences but still ignores current load.
- Use least connections (weighted if hardware differs) when connection lifetimes vary widely: WebSockets, uploads, streaming, long-polling.
- Least response time adapts to GC pauses and noisy neighbours but needs constant measurement and can make traffic oscillate.
- Power of two choices (sample two random servers, pick the less loaded) gives near-optimal spread with almost no coordination and avoids every balancer stampeding the same "least loaded" server.
- `hash(ip) % N` gives sticky sessions, but changing N to N+1 remaps about N/(N+1) of keys (about 80% with 4 servers); consistent hashing remaps only about 1/(N+1).
- Use many virtual nodes per server on the hash ring, or three random positions can leave one server owning more than half the keys.
- Prefer moving session state to a shared store like Redis over sticky routing, so any request can go anywhere; if you must pin, prefer consistent hashing in autoscaled fleets.

## Links

- [How Load Balancers Actually Distribute Traffic](https://blog.algomaster.io/p/how-load-balancers-actually-distribute-traffic) — The article itself; the companion YouTube video is only linked through a redirect.

## Packages and tools

- [NGINX](https://nginx.org) — Web server and load balancer that defaults to round robin · area: http-networking
- [HAProxy](https://www.haproxy.org) — Load balancer that also defaults to round robin · area: http-networking
- [Redis](https://redis.io) — Suggested shared session store so load balancing doesn't need stickiness · area: databases-orms
- [Apache Cassandra](https://cassandra.apache.org) — Database that partitions data with consistent hashing · area: databases-orms

## Worth learning next

- How AWS ALB and Kubernetes Services pick backends, and when to change the algorithm.
- Implement a consistent-hash ring with virtual nodes in Node.js.

## Source

- Issue on the web: https://blog.algomaster.io/p/how-load-balancers-actually-distribute-traffic
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0861dbf9dd0d72)
