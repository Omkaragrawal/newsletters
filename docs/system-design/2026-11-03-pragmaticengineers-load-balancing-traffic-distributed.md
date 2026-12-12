---
title: "Load Balancing: How Traffic Gets Distributed"
source: "Pragmatic Engineers"
date: 2026-11-03
topic: system-design
tags: [load-balancing, scalability, fault-tolerance, reverse-proxy]
link: "https://pragmaticengineers.substack.com/p/load-balancing-how-traffic-gets-distributed"
gmail_thread: "1a1a0a0913d431a8"
---

## Summary

A beginner-level primer on load balancing: why a single server becomes a bottleneck, how a load balancer picks a backend, how health checks remove failed servers, and the difference between Layer 4 and Layer 7 balancing. It stresses that the main benefit is often reliability rather than raw performance, and that the balancer itself must be made highly available.

## Key takeaways

- Algorithms: round robin (equal-capacity servers), weighted round robin (weights proportional to capacity, e.g. 3:2:1), least connections (best when request durations vary), IP hash (sticky routing for session affinity).
- DNS round robin is a lightweight form where the authoritative name server rotates IPs, but it ignores server health and load.
- Health checks (e.g. periodic `GET /health`) take failed instances out of rotation and add them back on recovery.
- Layer 4 balances on IP/port/TCP without inspecting payloads (fast); Layer 7 routes on URL, headers, cookies and methods (e.g. `/api/*` vs `/images/*` vs `/checkout/*`) at higher processing cost.
- Load balancing is what makes horizontal scaling and fault tolerance practical; run redundant balancers or a managed HA service to avoid a new single point of failure.

## Links

- [aws.amazon.com](https://aws.amazon.com/) — The post's only outbound link, used in a DNS example of typing a domain that a name server resolves to an IP address; the surrounding text is adapted from AWS's own explainer on load balancing. (summary from the article)

## Worth learning next

- AWS ALB vs NLB and how target-group health checks interact with Node.js graceful shutdown.
- Kubernetes Service/Ingress load balancing and readiness probes.

## Source

- Issue on the web: https://pragmaticengineers.substack.com/p/load-balancing-how-traffic-gets-distributed
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a1a0a0913d431a8)
