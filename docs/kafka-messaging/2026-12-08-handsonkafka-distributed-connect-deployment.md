---
title: "Day 35: Distributed Connect Deployment"
source: "Hands On Kafka"
date: 2026-12-08
topic: kafka-messaging
tags: [kafka-connect, fault-tolerance, at-least-once, rebalancing]
link: "https://handsonkafka.substack.com/p/day-35-distributed-connect-deployment-68d"
---

## Summary

A hands-on lesson proving Kafka Connect fault tolerance in distributed mode by hard-killing the worker that owns a running source task and checking it is reassigned and finishes without data loss. It stresses that a worker dying is different from a worker joining, explains how to make the failure reproducible, and defines "no data loss" precisely under at-least-once delivery.

## Key takeaways

- Use `docker kill`, not `docker stop`: an abrupt failure is what fault tolerance is about; a graceful stop is a cooperative rebalance.
- Connect workers use group-membership heartbeats like consumers; failure is only detected after the session timeout elapses, so demos should poll rather than assume fixed timings.
- To kill a task mid-stream reliably, add optional `max.records.per.poll` and `poll.delay.ms` configs that default to the old behaviour, and prove that with a test.
- "No data loss" here means every distinct record arrives at least once; a duplicate near the kill (read but offset not yet committed) is expected at-least-once behaviour.
- Verify with distinct IDs >= source count rather than an exact message count, which a harmless duplicate would fail.

## Worth learning next

- Kafka Connect offset commit intervals and exactly-once source connector support.
- Consumer group session timeout, heartbeat and rebalance protocol tuning (cooperative sticky assignor).
