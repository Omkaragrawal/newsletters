---
title: "Apache Kafka for AI Engineer: Event-Driven Architecture for Multi-Agent Systems"
source: "AI Engineering Insider"
date: 2026-12-01
topic: kafka-messaging
tags: [kafka, event-driven, agents, interview-prep, idempotency, outbox]
link: "https://aiengineeringinsider.substack.com/p/apache-kafka-for-ai-engineer-event"
gmail_thread: "1a232b1fc4557cb2"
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

## Links

### Reported by real candidates
- [Kafka Interview Questions for SDE I/II](https://medium.com/shoutloudz/kafka-interview-questions-for-sde-i-ii-6c61911ac687) — A Medium list of common Kafka interview questions for junior and mid-level engineers, covering topics and partitions, producers and consumers, consumer lag and performance tuning.
- [JP Morgan interview questions for a Java developer (7 years, Mumbai)](https://dev.to/kailashnirmal/jp-morgan-interview-question-answers-java-developer-7-years-experience-for-mumbai-4ibe) — A DEV post listing 21 questions a candidate faced for a JP Morgan Java role, from caching and Spring Boot to multithreading, including one on how a listener consumes from Kafka and how topics work.
- [Sapient interview experience for a 5-year Java developer](https://www.geeksforgeeks.org/sapient-interview-experience-5-years-experienced-java-developer/) — A GeeksforGeeks write-up of a five-round Sapient interview; the technical round asked how Kafka keeps data consistent and what an offset is.
- [Paytm interview experience 2020](https://www.geeksforgeeks.org/interview-experiences/paytm-interview-experience-2020/) — A candidate's account of a Paytm software engineer loop; when asked about message ordering in Kafka they proposed sequence numbers checked by the consumer.
- [Lowe's software engineer interview experience](https://leetcode.com/discuss/post/6912425/) — A LeetCode post on a Lowe's loop where Kafka came up repeatedly: its internals, log compaction from the hiring manager, and retries with dead-letter queues for failures.
- [Oracle IC-2 backend interview experience](https://leetcode.com/discuss/post/7369523/oracle-ic-2-interview-experience-backend-85b8/) — A write-up of an Oracle backend round focused on Kafka: producer and consumer idempotency, retries and offsets, delivery semantics, and keys and partitioning.
- [The Redis and Kafka interview questions I got asked 23 times](https://dev.to/moyuping/the-redis-kafka-interview-questions-i-got-asked-23-times-and-how-i-finally-answered-them-2ho) — A DEV article answering ten recurring Redis and Kafka questions with stories from a point-of-sale system, including delivery guarantees, rebalancing and eviction.
- [Walmart senior software engineer interview experience](https://leetcode.com/discuss/post/8193475/) — A LeetCode post on a Walmart senior loop whose system design round was to design Kafka around an infrastructure-provisioning and notification flow.
- [Uber L5a machine coding round](https://leetcode.com/discuss/post/1091960/) — A 2021 post describing an Uber machine-coding task to build a topic-based, Kafka-like publish/subscribe system where producers and consumers don't block each other.

## Packages and tools

- [Apache Kafka](https://kafka.apache.org) — Distributed event log; the post leans on Kafka 4.2's production-ready share groups and KIP-848 consumer rebalancing. · area: messaging-queues
- [Temporal](https://temporal.io) — Durable execution engine that holds long-running workflow state such as a two-day human approval, while Kafka only starts it and receives the result. · area: messaging-queues
- [LangGraph](https://github.com/langchain-ai/langgraph) — Agent graph runtime that does the reasoning step inside the Kafka/Temporal split. · area: ai-llm
- [Debezium](https://debezium.io) — CDC connector that tails the Postgres WAL for the transactional outbox; failing slots can fill the primary's disk. · area: databases-orms
- [Kafka Connect](https://kafka.apache.org/documentation/#connect) — Integration framework that brings database changes, SaaS events and documents into the agent platform. · area: messaging-queues
- [MirrorMaker 2](https://kafka.apache.org/documentation/#georeplication) — Cross-cluster replication with offset translation for disaster recovery and data residency. · area: messaging-queues
- [PostgreSQL](https://www.postgresql.org) — Source database for the outbox and the place for tenant row-level security. · area: databases-orms
- [Qdrant](https://github.com/qdrant/qdrant) — Vector database; the post uses collection aliases for zero-downtime embedding migrations and mandatory tenant filters. · area: databases-orms
- [FastAPI](https://github.com/fastapi/fastapi) — Python web framework; running Kafka consumers inside its Gunicorn workers causes rebalances on every worker recycle. · area: web-frameworks
- [Gunicorn](https://gunicorn.org) — Python WSGI server whose worker recycling triggers consumer-group rebalances. · area: web-frameworks
- [RabbitMQ](https://www.rabbitmq.com) — Message broker contrasted with Kafka: routing and per-message acks versus a retained, replayable log. · area: messaging-queues
- [Spring for Apache Kafka](https://spring.io/projects/spring-kafka) — Provides `@KafkaListener` and listener containers, cited in the J.P. Morgan question. · area: messaging-queues
- [Model Context Protocol (MCP)](https://modelcontextprotocol.io) — Tool protocol that can meet A2A agents on a shared event backbone. · area: ai-llm
- [A2A (Agent2Agent protocol)](https://a2a-protocol.org) — Agent-to-agent protocol for cross-team or vendor agents on the same backbone. · area: ai-llm

## Worth learning next

- KafkaJS/node-rdkafka consumer tuning for slow handlers (pause/resume, manual commits, per-key serialization) in a Node.js service.
- Transactional outbox + Debezium CDC with Postgres, and Temporal (TypeScript SDK) for long-running, human-in-the-loop workflows.

## Source

- Issue on the web: https://aiengineeringinsider.substack.com/p/apache-kafka-for-ai-engineer-event
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a232b1fc4557cb2)
