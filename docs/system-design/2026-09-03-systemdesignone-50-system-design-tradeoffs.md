---
title: "50 shades of system design"
source: "System Design One"
date: 2026-09-03
topic: system-design
tags: [trade-offs, consistency, caching, replication, resilience, message-queues]
link: "https://newsletter.systemdesign.one/p/system-design-tradeoffs"
gmail_thread: "1a0673a65bf68b9f"
---

## Summary

Issue #174 lists 50 system design trade-offs, each as a pair with when to pick which side. They span performance (latency vs throughput, tail latency, compression, caching, indexes, utilisation), data (CAP during partitions, replication modes, quorums, isolation levels, concurrency control, B-tree vs LSM, partitioning, sharding, event sourcing), architecture (scaling, stateless compute, monolith vs microservices, CQRS, sagas vs 2PC), messaging (queue vs log, delivery guarantees, ordering, push vs pull, batch vs stream), APIs (REST vs GraphQL, unary vs streaming RPC, sync vs async APIs) and resilience (retries, timeouts, idempotency, circuit breakers, load shedding, backpressure, active-active, RTO/RPO). The point: there is no best architecture, only the trade-off your workload can afford.

## Key takeaways

- Hedged or redundant requests cut p99 latency but spend extra capacity; use them only where tail latency matters.
- Trace sampling saves cost but can drop the trace you later need; keep full tracing for critical paths or errors.
- Local in-process caches are fastest but each instance has its own copy; a shared cache adds a network hop but keeps instances consistent.
- Optimistic concurrency suits rare conflicts; pessimistic locks suit frequent or costly ones. Serializable isolation prevents anomalies at the cost of more aborts and retries under contention.
- Leveled LSM compaction favours reads with more rewrites; universal compaction favours writes but reads check more files.
- Range partitioning keeps key locality for range queries; hash partitioning spreads writes evenly.
- A message queue hands each task to one worker; an event log (Kafka) retains events so many consumers can read and replay them.
- At-least-once delivery needs idempotent consumers; exactly-once needs extra coordination, transactions or dedup. Kafka-style partitioned ordering trades global order for parallelism.
- Retries can amplify overload; cap them and pair them with idempotency keys. Deep queues absorb spikes but let work go stale; backpressure stops the backlog growing.
- Sagas (choreography for simple flows, orchestration for complex ones with central recovery) replace 2PC for long-running workflows where services need autonomy.
- Fewer replica acknowledgements give lower write latency but more risk of losing acknowledged messages (for example Kafka `acks`).

## Links

- [50 shades of system design](https://newsletter.systemdesign.one/p/system-design-tradeoffs) — The issue on the web; its footnotes for each trade-off sit behind links that are tracking redirects and could not be resolved (not read: from issue text).

## Packages and tools

- [Auth0](https://auth0.com) — Identity platform; the issue's sponsor, now with a free plan and B2B plans · area: security

## Worth learning next

- Kafka producer `acks`, idempotent producers and transactions, mapped to the durability and exactly-once trade-offs here.
- Hedged requests and retry budgets in a Node.js HTTP client.

## Source

- Issue on the web: https://newsletter.systemdesign.one/p/system-design-tradeoffs
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0673a65bf68b9f)
