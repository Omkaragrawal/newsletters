---
title: "How Load Balancers Actually Work"
source: "AlgoMaster (Ashish Pratap Singh)"
date: 2026-01-08
topic: system-design
tags: [load-balancing, health-checks, sticky-sessions, tls, high-availability]
link: "https://blog.algomaster.io/p/how-load-balancers-actually-work"
gmail_thread: "19b9d97314538ca3"
---

## Summary

A full tour of load balancers beyond the definition: six routing algorithms, Layer 4 vs Layer 7 balancing, passive and active health checks with fail-out and fail-in thresholds, sticky sessions and why externalised sessions are better, three TLS patterns (termination, passthrough, re-encryption), and how to make the load balancer itself highly available (active-passive with a VIP, active-active, or managed cloud LBs). A later AlgoMaster post on the same blog goes deeper on the algorithms alone; see [How Load Balancers Actually Distribute Traffic](../system-design/2026-09-09-algomaster-load-balancers-distribute-traffic.md).

## Key takeaways

- L4 (AWS NLB, HAProxy TCP mode) sees only IPs, ports and protocol, pins a TCP connection to one backend, is fast and protocol-agnostic, but can't route by path or see status codes. L7 (AWS ALB, NGINX, HAProxy HTTP mode) routes on path, headers and cookies, sees 5xx rates and latency, and can terminate TLS, at the cost of parsing overhead.
- Weighted least connections scores servers as active connections / weight (10/5 = 2.0 beats 6/2 = 3.0), handling mixed instance sizes and mixed request durations together.
- Least response time gives the best perceived latency but can overreact to noise; it needs smoothing and stable observation windows.
- Use both health-check types: passive (for example 3 consecutive 5xx marks a server unhealthy) catches real user-path failures but only after users are hit and not at low traffic; active probes (`GET /health` every 10 s) catch failures before users do.
- Health check depth matters: a TCP check only proves the port is open; an HTTP check proves the app answers in time (200, body "OK", under 500 ms); an app-level check reports dependencies (database, cache, external API "degraded").
- Use thresholds both ways: e.g. three failed probes to remove a server, two passing probes to bring it back, plus slow start so a recovered server warms caches before taking full traffic.
- Sticky sessions cause hot servers, user-visible logouts on failover, and new capacity that only helps new users; store sessions in Redis, Memcached or DynamoDB so any backend can serve any request.
- TLS termination at the LB saves backend CPU and centralises certificates but leaves internal traffic plain; passthrough keeps end-to-end encryption but forces L4; re-encryption gives both inspection and encryption at double the crypto cost.
- The LB is itself a single point of failure: active-passive pairs share a virtual IP via VRRP/Keepalived (idle standby, non-zero failover window), active-active uses DNS or upstream routing (better utilisation, harder stickiness), and managed cloud LBs span AZs by default.

## Links

- [OSI Model (AlgoMaster)](https://algomaster.io/learn/system-design/osi) — Walks through the seven OSI layers and where TCP, IP, DNS and HTTP sit, following a browser request down and back up the stack, and notes the TCP/IP model is closer to how the internet really works.

## Packages and tools

- [AWS Network Load Balancer](https://aws.amazon.com/elasticloadbalancing/network-load-balancer/) — Managed Layer 4 load balancer, the L4 example. · area: devops-infra
- [AWS Application Load Balancer](https://aws.amazon.com/elasticloadbalancing/application-load-balancer/) — Managed Layer 7 load balancer with content-based routing and TLS termination. · area: devops-infra
- [HAProxy](https://www.haproxy.org/) — Open-source load balancer that works in TCP (L4) or HTTP (L7) mode. · area: http-networking
- [NGINX](https://nginx.org/) — Web server and L7 reverse proxy/load balancer. · area: http-networking
- [Keepalived](https://www.keepalived.org/) — Linux tool using VRRP to move a virtual IP to the standby load balancer when the active one fails. · area: devops-infra
- [Redis](https://redis.io/) — Common external session store that removes the need for sticky sessions. · area: databases-orms

## Worth learning next

- ALB vs NLB choices for Node.js services on AWS (WebSockets, gRPC, TLS termination, target health checks).
- Writing a `/health` vs `/ready` endpoint in Node.js that checks dependencies without making every probe hit the database hard.

## Source

- Issue on the web: https://blog.algomaster.io/p/how-load-balancers-actually-work
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19b9d97314538ca3)
