---
title: "5 Distributed System Communication Patterns and When to Use Each"
source: "System Design Nuggets"
date: 2026-09-22
topic: system-design
tags: [distributed-systems, pub-sub, grpc, circuit-breaker, idempotency, system-design-interview]
link: "https://designgurus.substack.com/p/5-communication-patterns-every-system"
gmail_thread: "1a0c95c797dc72bd"
---

## Summary

The post argues that communication between machines, not computation inside them, decides whether a distributed system works, and that interview answers should name patterns rather than technologies. It defines five patterns (request-response, publish-subscribe, streaming, push notifications, gossip) and covers the first in full and the second in part, with mechanism, failure modes and interview phrasing. The email is cut off during the pub/sub failure modes, so streaming, push and gossip are not covered here.

## Key takeaways

- Give pattern answers, not technology answers: "a persistent ordered event stream because several services consume the same events independently and new ones need replay" beats "I'd use Kafka".
- Use request-response only when the caller cannot proceed without the result (auth, inventory check at checkout, a value the next step needs).
- Its three failure modes: timeouts (no timeout means blocked threads pile up until the caller's pool is exhausted, which circuit breakers prevent), partial failure (a lost response plus retry runs a non-idempotent operation twice, so state changes need idempotency keys) and amplification (p99 of a call chain is roughly the sum of each hop's p99).
- Example interview spec: gRPC for a hot internal auth call, 200 ms timeout, circuit breaker opening at 50% failures over 30 seconds, fail fast when open.
- Pub/sub delivers one event to every subscriber; persistent brokers (Kafka, cloud pub/sub) keep events for disconnected subscribers, transient ones (Redis Pub/Sub) lose them.
- Kafka's log model lets each consumer group keep its own offset, so new consumers can replay history and slow ones do not hold back others; watch fan-out amplification on hot topics.

## Links

- [5 Distributed System Communication Patterns and When to Use Each](https://designgurus.substack.com/p/5-communication-patterns-every-system) — The post itself; the email stops partway through pub/sub (not read: from issue text).

## Packages and tools

- [gRPC](https://grpc.io/) — Request-response over HTTP/2 with binary serialisation and typed schemas · area: http-networking
- [Apache Kafka](https://kafka.apache.org/) — Log-based pub/sub with per-consumer-group offsets and replay · area: messaging-queues
- [Redis Pub/Sub](https://redis.io/docs/latest/develop/interact/pubsub/) — Transient pub/sub where events sent while a subscriber is offline are lost · area: messaging-queues
- [Amazon SNS](https://aws.amazon.com/sns/) — Managed pub/sub fan-out service · area: messaging-queues
- [Google Cloud Pub/Sub](https://cloud.google.com/pubsub) — Managed persistent pub/sub · area: messaging-queues

## Worth learning next

- Add timeouts, a circuit breaker (for example opossum) and idempotency keys to an outbound HTTP client in a Node.js service.
- Gossip protocols for membership and failure detection, the part the email cut off.

## Source

- Issue on the web: https://designgurus.substack.com/p/5-communication-patterns-every-system
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0c95c797dc72bd)
