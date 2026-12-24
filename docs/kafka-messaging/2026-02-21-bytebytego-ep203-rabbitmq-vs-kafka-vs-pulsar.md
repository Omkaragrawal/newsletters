---
title: "EP203: RabbitMQ vs Kafka vs Pulsar"
source: "ByteByteGo"
date: 2026-02-21
topic: kafka-messaging
tags: [kafka, rabbitmq, pulsar, graphql, rest, message-brokers]
link: "https://blog.bytebytego.com/p/ep203-rabbitmq-vs-kafka-vs-pulsar"
gmail_thread: "19c810d9008233ba"
---

## Summary

A weekly ByteByteGo refresher. The main piece contrasts the mental models behind RabbitMQ (a broker that routes and deletes messages after acknowledgement), Kafka (a retained, replayable distributed log) and Pulsar (brokers for serving plus BookKeeper for storage). A second piece compares REST and GraphQL on who decides the response shape and where caching lives. The issue also lists two videos, on why Redis is popular and on what agent skills are.

## Key takeaways

- RabbitMQ: producers publish to exchanges that route to queues; consumers compete, messages are pushed, acked and removed, which suits task distribution and "do this once" workflows.
- Kafka: producers append to partitions and data stays for the retention period regardless of consumption; consumers pull by offset and can replay, so many teams can read the same events at different times.
- Pulsar separates compute (stateless brokers) from storage (Apache BookKeeper ledgers) and tracks consumer position with cursors, so storage and serving scale independently and both streaming and queue patterns work.
- Choose by data flow, retention and how many times data is read, not by raw speed or popularity.
- REST lets the server fix the shape and gets HTTP caching (ETag, Cache-Control, CDNs) for free; GraphQL lets the client pick fields and aggregates across services through resolvers, moving complexity and caching (persisted queries, response caches) to the application layer.

## Packages and tools

- [RabbitMQ](https://github.com/rabbitmq/rabbitmq-server) — Message broker with exchanges, queues and acknowledgements. · area: messaging-queues
- [Apache Kafka](https://github.com/apache/kafka) — Distributed, partitioned, replayable event log. · area: messaging-queues
- [Apache Pulsar](https://github.com/apache/pulsar) — Messaging and streaming platform with separate broker and storage layers. · area: messaging-queues
- [Apache BookKeeper](https://github.com/apache/bookkeeper) — Durable ledger storage used by Pulsar. · area: messaging-queues
- [GraphQL](https://github.com/graphql/graphql-spec) — Query language where clients choose response fields. · area: http-networking
- [Redis](https://github.com/redis/redis) — In-memory data store, topic of the issue's video. · area: databases-orms

## Worth learning next

- Kafka consumer groups and offset management in Node.js (kafkajs or the Confluent client) versus RabbitMQ work queues with amqplib.
- When Pulsar's tiered storage and per-message acks beat running Kafka plus a separate queue.

## Source

- Issue on the web: https://blog.bytebytego.com/p/ep203-rabbitmq-vs-kafka-vs-pulsar
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19c810d9008233ba)
