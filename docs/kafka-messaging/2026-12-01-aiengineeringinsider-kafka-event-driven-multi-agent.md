---
title: "Apache Kafka for AI Engineer: Event-Driven Architecture for Multi-Agent Systems"
source: "AI Engineering Insider"
date: 2026-12-01
topic: kafka-messaging
tags: [kafka, event-driven, agents, interview-prep, idempotency, outbox]
link: "https://aiengineeringinsider.substack.com/p/apache-kafka-for-ai-engineer-event"
---

## Summary

Argues that a multi-agent LLM system is a distributed system and that synchronous call chains break once agents are slow, expensive and nondeterministic. It lays out why Kafka fits (decoupling, replayable shared history, ordering, backpressure, integration) with a clean split: Kafka moves events, Temporal holds long-running workflow state, LangGraph does the reasoning. The bulk is 50 Kafka interview questions with concise answer hints, many of them general Kafka production knowledge.

## Key takeaways

- Kafka gives agents decoupling in time, rate, topology and latency; replay (re-run last week's traffic through a new prompt or model); audit trails via correlation/causation IDs; and compacted topics as regenerable agent state.
- Long LLM calls cause `max.poll.interval.ms` evictions, rebalances and duplicate work: decouple polling from processing, use static membership/KIP-848, make executors idempotent. Scale LLM consumers on time lag, not CPU.
- Exactly-once stops at the Kafka boundary: a refund email or payment retry still needs an idempotency key at the side effect; treat a timeout as an unknown outcome and reconcile before retrying.
- Durability: RF=3 is not enough with `min.insync.replicas=1`; use minISR 2, `acks=all`, no unclean leader election, rack-aware placement.
- Transactional outbox with Debezium gives "event exists iff commit happened"; watch replication-slot WAL growth (`max_slot_wal_keep_size`, heartbeats, slot-lag alerts).
- Share groups (production-ready since Kafka 4.2) suit independent variable-length jobs like embeddings; keep consumers out of web worker processes (each Gunicorn/worker recycle triggers a rebalance).
- Schema evolution for replay needs transitive backward (prefer FULL_TRANSITIVE) compatibility; renames are delete + add, so use expand-and-contract. Guard against agent ping-pong loops with causation-depth limits and per-incident token budgets.

## Worth learning next

- KafkaJS/node-rdkafka consumer tuning for slow handlers (pause/resume, manual commits, per-key serialization) in a Node.js service.
- Transactional outbox + Debezium CDC with Postgres, and Temporal (TypeScript SDK) for long-running, human-in-the-loop workflows.
