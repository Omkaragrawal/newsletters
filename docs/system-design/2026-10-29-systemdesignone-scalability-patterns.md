---
title: "Everyone is a scalability expert till traffic spikes"
source: "System Design One"
date: 2026-10-29
topic: system-design
tags: [scalability, sharding, consistent-hashing, replication, cqrs, system-design-interview]
link: "https://newsletter.systemdesign.one/p/scalability-patterns-system-design"
gmail_thread: "1a18842111407840"
---

## Summary

Part 1 of a series on scalability walks through 11 patterns that come up in system design interviews, each with its benefit, its cost and when to use it. It moves from vertical and horizontal scaling to stateless services, loose coupling, modular and event-driven architecture, and shared-nothing designs. It then covers data-layer scaling with sharding, consistent hashing, replication and CQRS. The closing advice is to find the actual bottleneck, start small, measure, and add patterns only when needed.

## Key takeaways

- Vertical scaling is fastest (no code changes) but has hard limits and a single point of failure; horizontal scaling needs load balancing and a decision about where state lives.
- Keep services stateless by storing sessions in Redis, a database or a signed JWT, avoid sticky sessions, and make operations idempotent.
- Event-driven designs decouple producers from slow consumers but bring late, duplicate and out-of-order events and eventual consistency, so consumers must be idempotent.
- Sharding strategies: hash (even spread, poor range queries), range (good range queries, hot shards), directory (flexible, extra dependency); cross-shard queries become scatter-gather and re-sharding often uses CDC.
- Consistent hashing on a ring with virtual nodes moves only a fraction of keys when nodes join or leave, though hot keys can still unbalance load.
- Replication modes trade latency for durability (async, semi-sync, sync); send read-after-write-sensitive reads to the primary, and use leader election plus fencing tokens for safe failover.
- CQRS separates read and write models (often synced via events) for workloads with very different read/write needs, but it is overkill for simple CRUD.

## Links

### References
- [Consistent Hashing and Random Trees (Karger et al., 1997)](https://dl.acm.org/doi/10.1145/258533.258660) — The original STOC paper that introduced consistent hashing for distributed caching, which the article cites as the source of the hash-ring idea. (not read: failed)
- [Site Reliability Engineering (Google), table of contents](https://sre.google/sre-book/table-of-contents/) — The free online SRE book's chapter list; the article points to its chapters on frontend and datacenter load balancing, handling overload and cascading failures.
- [Release It! Second Edition (Michael Nygard)](https://pragprog.com/titles/mnee2/release-it-second-edition/) — The publisher's page for the book on building production systems that survive real-world stress, covering stability patterns such as circuit breakers and bulkheads, plus cloud-native design and chaos engineering.
- [Kubernetes: Horizontal Pod Autoscaling](https://kubernetes.io/docs/tasks/run-application/horizontal-pod-autoscale/) — Official docs on how a HorizontalPodAutoscaler adds or removes Pods of a Deployment or StatefulSet to match demand, as opposed to giving existing Pods more resources.
- [What is Amazon EC2 Auto Scaling?](https://docs.aws.amazon.com/autoscaling/ec2/userguide/what-is-amazon-ec2-auto-scaling.html) — AWS guide to Auto Scaling groups that keep instance counts between minimum, maximum and desired capacity, with health checks, zone balancing, Spot mixing, instance refresh and lifecycle hooks.
- [Redis documentation](https://redis.io/docs/latest/) — The Redis docs landing page with quick starts for using Redis as a cache, primary database or vector store, plus client libraries and deployment options.
- [Cloudflare: What is a CDN?](https://www.cloudflare.com/learning/cdn/what-is-a-cdn/) — Explainer on content delivery networks as geographically spread caching servers that cut load times and origin bandwidth and help keep sites up.
- [Martin Fowler: CQRS](https://martinfowler.com/bliki/CQRS.html) — Fowler's short entry defining separate models for updates and reads, with the warning that it adds risky complexity and belongs only in specific bounded contexts.
- [PostgreSQL: High Availability, Load Balancing, and Replication](https://www.postgresql.org/docs/current/high-availability.html) — The PostgreSQL docs chapter comparing standby servers and replication approaches, including the trade-off between synchronous (no loss, slower) and asynchronous (faster, possible stale or lost data) replication.

## Packages and tools

- [Redis](https://redis.io) — In-memory data store suggested for shared session state so app servers stay stateless. · area: databases-orms
- [JSON Web Token (JWT)](https://jwt.io) — Signed token format used to carry session data with each request instead of storing it on one server. · area: security
- [Kubernetes Horizontal Pod Autoscaler](https://kubernetes.io/docs/tasks/run-application/horizontal-pod-autoscale/) — Scales Pods in and out with load; cited for horizontal scaling. · area: devops-infra
- [Amazon EC2 Auto Scaling](https://aws.amazon.com/ec2/autoscaling/) — Adds and removes EC2 instances to match demand; cited for horizontal scaling. · area: devops-infra
- [PostgreSQL](https://www.postgresql.org) — Relational database whose replication docs back the replication section. · area: databases-orms
- [Cloudflare CDN](https://www.cloudflare.com/application-services/products/cdn/) — Content delivery network referenced for caching content close to users. · area: http-networking

## Worth learning next

- Running stateless Node.js services behind a load balancer with Kubernetes Horizontal Pod Autoscaler and Redis-backed sessions.
- Kafka-based event-driven design with idempotent consumers, and CQRS read models built from Kafka topics.

## Source

- Issue on the web: https://newsletter.systemdesign.one/p/scalability-patterns-system-design
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a18842111407840)
