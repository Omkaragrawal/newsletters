---
title: "28 System Design Concepts to Learn"
source: "Pragmatic Engineers"
date: 2026-10-30
topic: system-design
tags: [system-design, interview-prep, distributed-systems, resilience, caching]
link: "https://pragmaticengineers.substack.com/p/28-system-design-concepts-to-learn"
---

## Summary

A reference of 28 system design concepts, each explained as the failure it prevents, how it prevents it, and how to use it in an interview answer. The concepts fall into five groups: scaling and performance, data and storage, consistency and coordination, messaging and async processing, and reliability and resilience. The idea is that starting from the failure makes each pattern stick, instead of memorising "use a circuit breaker". Each entry also names the follow-up question interviewers tend to ask.

## Key takeaways

- Scaling: name the load-balancing algorithm and why (least-connections for long requests, consistent hashing for cache locality). Always cover cache invalidation and the thundering herd. Horizontal scaling means moving sessions, local caches and locks to a shared layer.
- Indexes turn O(n) scans into O(log n) lookups but slow writes and use storage. Connection pools must be sized between queueing (too small) and exhausting the DB's limit (too large).
- Data: talk about replication lag (stale reads from async replicas), say what your shard key optimises and what it breaks (cross-shard joins), and use consistent hashing so adding a node moves only nearby keys.
- Consistency: apply CAP to the case (ledger favours consistency, like-counter favours availability). For leader election, explain how a dead leader is told apart from a slow one. Distributed locks need leases, and a lease that expires while the holder still works is the classic trap.
- Messaging: queues give each message to one consumer, pub/sub to every subscriber. Real systems give at-least-once delivery; "effectively exactly-once" comes from idempotent consumers and idempotency keys, not from the transport.
- Sagas replace cross-service ACID with local transactions plus compensating actions, run by orchestration or choreography.
- Resilience: rate limiting needs a fail-open or fail-closed decision for when its store is down. Circuit breakers need a fallback. Backoff needs jitter. Timeouts need a budget across the call chain. Bulkheads split pools per dependency, and graceful degradation keeps nice-to-have features off the critical path.

## Worth learning next

- Kafka delivery semantics in practice: producer idempotence, transactions and idempotent consumers in Node.js (KafkaJS) for effectively-exactly-once processing.
- Resilience in Node.js services: timeouts with AbortController, retries with jittered backoff, and a circuit-breaker library such as opossum.
- Running leader election and distributed locks on Kubernetes using etcd-backed Lease objects.
