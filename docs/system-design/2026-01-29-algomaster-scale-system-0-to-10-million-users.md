---
title: "How I'd Scale a System from 0 to 10 million+ Users"
source: "AlgoMaster (Ashish Pratap Singh)"
date: 2026-01-29
topic: system-design
tags: [scalability, caching, read-replicas, sharding, autoscaling, connection-pooling]
link: "https://blog.algomaster.io/p/scaling-a-system-from-0-to-10-million-users"
gmail_thread: "19c07f9a81e3ac72"
---

## Summary

A seven-stage roadmap for growing a system from one server to a multi-region platform, with the bottleneck that triggers each step and the trade-off each fix brings: single server, separate database, load balancer and horizontal scaling, caching plus read replicas plus CDN, auto-scaling with stateless servers and JWTs, sharding plus microservices plus message queues, and multi-region with CQRS and advanced caching. It ends with what changes beyond 10 million users (polyglot persistence, custom stores like TAO, Spanner, EVCache and Schemaless, and edge compute). The user ranges are rough guides, not rules.

## Key takeaways

- Scale in response to measured bottlenecks, not hypothetical traffic: a single $20-50/month VPS is fine until CPU or memory sits above 70-80%, heavy queries slow the API at peak, or a background job crash takes the web server down.
- Add connection pooling as soon as the database is separate: each PostgreSQL connection costs about 5-10 MB, and new connections add 50-100 ms (TCP, TLS, auth). With PgBouncer in transaction mode, 20-30 real connections can serve about 100 app connections, often a 3-5x efficiency gain.
- Horizontal scaling needs stateless servers: sticky sessions are a stopgap (lost sessions on failover, uneven load); move sessions to Redis, then consider JWTs with short-lived access tokens (about 15 minutes) and long-lived refresh tokens (about 7 days) because JWTs can't be revoked before expiry.
- Caching (cache-aside with TTLs, explicit invalidation on writes), read replicas and a CDN together can take 90%+ of load off the database for read-heavy apps (10:1 or higher read-to-write).
- Replica lag breaks read-your-writes: route a user's reads to the primary for a short window after their write, track their last write time, or always read critical just-updated data from the primary.
- Auto-scaling settings that avoid thrashing: at least 2 instances, scale up at about 70% CPU with a 3-minute cooldown, scale down at about 30% with a longer 10-minute cooldown, and a warm-up period before new instances count as capacity. Scale up aggressively, down conservatively.
- Sharding is a one-way door (cross-shard joins and transactions, multiplied migrations and backups): exhaust query tuning, vertical scaling, replicas, caching, archival and pooling first. Consistent hashing means adding a fourth shard moves about 25% of keys instead of about 75%.
- Put non-critical work behind a queue ("do the write now, do the heavy work later"): payment check, inventory and order record stay synchronous; email, analytics, fulfilment and CRM sync consume an OrderPlaced event, with retries and a dead letter queue.
- Go multi-region active-passive first; active-active needs conflict resolution and eventual consistency. Keep strong consistency only for payments, inventory and other money-like data. Write-behind caching only suits data where some loss is acceptable (view counts).

## Packages and tools

- [PgBouncer](https://www.pgbouncer.org/) — Lightweight PostgreSQL connection pooler with session, transaction and statement pooling modes. · area: databases-orms
- [Redis](https://redis.io/) — In-memory store used as the shared session store and cache-aside layer. · area: databases-orms
- [Memcached](https://memcached.org/) — Simpler key-value cache alternative to Redis. · area: databases-orms
- [Supabase](https://supabase.com/) — Managed PostgreSQL platform the author uses for his own product. · area: databases-orms
- [Apache Kafka](https://kafka.apache.org/) — Event streaming platform named for decoupling producers from consumers. · area: messaging-queues
- [RabbitMQ](https://www.rabbitmq.com/) — Message broker option for async processing. · area: messaging-queues
- [Amazon SQS](https://aws.amazon.com/sqs/) — Managed queue option for background work. · area: messaging-queues
- [Cloudflare Workers](https://workers.cloudflare.com/) — Edge compute running JavaScript/WASM at 250+ locations. · area: devops-infra
- [Deno Deploy](https://deno.com/deploy) — Globally distributed JavaScript runtime for edge workloads. · area: runtime

## Worth learning next

- PgBouncer transaction pooling with Node.js drivers (pg, Prisma): what breaks (session-level prepared statements, advisory locks) and how to configure around it.
- Designing an outbox plus Kafka consumer path for "do the write now, the heavy work later" in a Node.js order service.
- Read-your-writes routing with replicas on AWS RDS or Aurora.

## Source

- Issue on the web: https://blog.algomaster.io/p/scaling-a-system-from-0-to-10-million-users
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19c07f9a81e3ac72)
