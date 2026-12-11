---
title: "10 Distributed Systems Failure Scenarios Every Backend Engineer Should Know"
source: "System Design Nuggets (Design Gurus)"
date: 2026-11-13
topic: system-design
tags: [distributed-systems, fault-tolerance, split-brain, cascading-failure, idempotency]
link: "https://designgurus.substack.com/p/10-distributed-systems-failure-scenarios"
---

## Summary

A catalogue of ten recurring failure shapes in distributed systems (partial failure, partitions and split brain, cascading failure, retry storms, clock skew, gray failure, async replication data loss, duplicate/out-of-order messages, resource exhaustion, correlated failures), each with a story, why it is hard to detect, defences and the interview angle. The email covers the vocabulary and the first four scenarios in depth.

## Key takeaways

- The root ambiguity: a timeout cannot tell a lost request, a crash before processing, a lost reply and a slow server apart, so a "failed" call may have taken effect.
- Partial failure (charged but no order): layer idempotency keys, a transactional outbox, sagas with compensation, reconciliation jobs, and query-before-retry after timeouts.
- Split brain: majority quorums (Raft/Paxos) with odd cluster sizes, fencing tokens checked by the protected resource, STONITH before promoting a new primary; decide per system whether to favour consistency or availability during a partition (CAP/PACELC).
- Cascading failure is a feedback loop: lost cache nodes push load to the DB, latency exhausts connection pools, health checks remove servers and concentrate load further. Restarts don't help while load stays high.
- Break the loop with load shedding (serve 70% well rather than 100% badly, shed low-value traffic first), propagated deadlines, circuit breakers, bulkheads, backpressure, DB connection limits and staged recovery with warm caches.
- Retry storms and thundering herds (mass retries, synchronised cache expiry, mass reconnects) multiply load on a struggling system; they need backoff with jitter and retry budgets.

## Worth learning next

- Fencing tokens and leader election with etcd or Redis locks, and why naive Redis locks are unsafe.
- Load shedding and deadline propagation in Node.js services (AbortController, request timeouts).
