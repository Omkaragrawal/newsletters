---
title: "Master Microservices: Top 14 Scenario-Based Interview Questions You Need to Know in 2027"
source: "System Design One"
date: 2026-11-25
topic: architecture
tags: [microservices, interview-prep, distributed-transactions, resilience, grpc]
link: "https://newsletter.systemdesign.one/p/microservices-scenario-based-interview-questions"
---

## Summary

Fourteen scenario-style microservices interview questions, each with an explanation, tips for a strong answer, a likely follow-up and a common mistake. Topics run from async messaging, eventual consistency and retries through distributed transactions (2PC, saga, TCC), independent deployability, BFF, bulkheads, service discovery, config management, monolith-first and Conway's law.

## Key takeaways

- Use queues when the caller does not need an immediate answer; assume at-least-once delivery with idempotent consumers and DLQs; get per-entity ordering by keying messages (e.g. order ID) to one partition.
- Eventual consistency is not no consistency: fix the user's own view with read-your-writes, keep strong consistency for money and stock, and use version numbers to detect conflicting writes instead of silent last-write-wins.
- Retries: timeout slightly above normal worst-case latency, retry only transient errors and idempotent operations, exponential backoff with jitter and a cap, and retry at one layer only to avoid 3x3 amplification.
- Cross-database money movement: explain the crash case first, then choose saga or try-confirm-cancel with a transfer ID, idempotent steps and a reconciliation job; 2PC holds locks and blocks if the coordinator dies after votes.
- Independent deploys need backward-compatible contracts, contract tests and expand-and-contract renames; if services must ship together you have a distributed monolith.
- Size bulkhead pools from load tests (calls per second times normal latency, plus headroom); start with a modular monolith with enforced module boundaries and own tables, extracting services on clear signals; one owning team per service (Conway's law).

## Worth learning next

- Implementing saga or TCC for a payment flow in Node.js with an outbox.
- Consumer-driven contract testing (Pact) for Node.js services.
