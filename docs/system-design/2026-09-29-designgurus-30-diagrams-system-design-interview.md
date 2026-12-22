---
title: "30 Diagrams You Should Be Able to Draw in a System Design Interview"
source: "System Design Nuggets"
date: 2026-09-29
topic: system-design
tags: [system-design-interview, diagrams, load-balancing, caching, scaling]
link: "https://designgurus.substack.com/p/every-system-design-diagram-youll"
gmail_thread: "1a0eb09dc1122cb0"
---

## Summary

A reference of thirty whiteboard diagrams for system design interviews in three groups (core infrastructure, data and storage, distributed systems), each with what to draw, what it shows and the insight it makes obvious. The email carries only the first six (free preview only): the client-server request cycle with latency budget, load balancer with health checks, CDN hit vs miss, horizontal vs vertical scaling, stateful vs stateless servers, and the start of the API gateway diagram.

## Key takeaways

- On a typical request, DNS, TCP and TLS setup can cost 70-120 ms, more than app processing and the DB query together; this is why CDNs, keep-alive and HTTP/2 matter so much.
- Health checks are what make a load balancer a resilience tool: a failed node leaves the pool within one check interval and capacity degrades instead of failing.
- A CDN miss is paid once per edge node; hit rate is the metric that decides most users' latency.
- Vertical scaling hits a hardware ceiling and is a single point of failure; horizontal scaling needs stateless servers, otherwise sticky routing kills the resilience benefit.
- Moving sessions to a shared store (for example Redis) costs one component but lets any server handle any user.

## Links

- [30 Diagrams You Should Be Able to Draw in a System Design Interview](https://designgurus.substack.com/p/every-system-design-diagram-youll) — the full post with all thirty diagrams.

## Worth learning next

- Drawing consistent hashing, replication lag and quorum diagrams from memory.
- Latency numbers every engineer should know.

## Source

- Issue on the web: https://designgurus.substack.com/p/every-system-design-diagram-youll
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0eb09dc1122cb0)
