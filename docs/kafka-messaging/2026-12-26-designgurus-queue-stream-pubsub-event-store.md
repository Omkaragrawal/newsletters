---
title: "Queue, Stream, Pub/Sub, or Event Store? 4 Questions That Pick the Right One"
source: "System Design Nuggets"
date: 2026-12-26
topic: kafka-messaging
tags: [message-queues, pub-sub, event-streaming, event-sourcing, system-design]
link: "https://designgurus.substack.com/p/queue-vs-stream-vs-pubsub-vs-event"
gmail_thread: "1a2b34d6823f3518"
---

## Summary

Uses one order flowing to a warehouse, a receipt service and analytics to explain when to use a queue, pub/sub, a stream or an event store. The deciding question is what should happen to a message once someone has processed it, and the post turns that into a four-question decision tree applied to one responsibility at a time. The email is cut at the paywall just as it starts on queue acknowledgement and crash timing, so only the framework and the queue intro are covered.

## Key takeaways

- Ask the four questions in order, strongest requirement first: (1) do the events define the official state? use an event store; (2) must consumers go back in time? use a stream with long enough retention; (3) do several independent subscribers need the same fact? use pub/sub; (4) should exactly one worker own each task? use a queue.
- Replay is not free: replaying 48 hours to fix a double-counting report is fine for a reporting consumer, but replaying into the warehouse or receipt service ships a second package and sends a second receipt, so side-effecting consumers need idempotency before anyone presses Replay.
- Apply the tree per responsibility ("assign a shipment to a worker"), not per system ("build an order system"), because one order needs different delivery semantics for each consumer.
- A queue shares a backlog: adding workers adds throughput without duplicating work; a message is removed after the worker acknowledges, and a crash before the ack can make it visible again.
- If none of the four apply and the caller needs an immediate answer from one service, a direct synchronous request is probably the better fit than async messaging.
- Starting from the strongest need matters because streams can also fan out and event stores can also replay; choosing the weaker tool first can lose history you need later.

## Worth learning next

- Kafka consumer groups versus fan-out to multiple groups: how one Kafka topic behaves like a queue or like pub/sub.
- Idempotent consumers and the outbox pattern for side-effecting services in a Node.js backend.
- Event sourcing basics: rebuilding state from an event log and when it is worth the complexity.

## Source

- Issue on the web: https://designgurus.substack.com/p/queue-vs-stream-vs-pubsub-vs-event
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a2b34d6823f3518)
