---
title: "Airbnb Tested DB Migrations With Real Production Traffic"
source: "Hungry Minds"
date: 2026-10-12
topic: databases
tags: [mysql, migrations, testing, postgres, digest]
link: "https://hungrymindsdev.substack.com/p/airbnb-tested-db-migrations-with"
---

## Summary

A weekly engineering digest whose lead story is Airbnb's system for capturing real MySQL traffic and replaying it against a test database before upgrades and capacity changes. Other items cover Postgres full-text search, Kubernetes' move to cgroup v2, MongoDB Atlas Infinite's disaggregated compute/storage, MCP cross-app access in TypeScript, Spanner Omni going GA outside Google Cloud, and a tip on using SKIP LOCKED for Postgres-backed job queues.

## Key takeaways

- Airbnb captures queries at the ProxySQL layer, giving one capture point across Java, Python and Ruby services without touching each app; a sidecar ships logs to object storage before proxy disks fill.
- A log processor rebuilds transactions per cluster in five-minute buckets; inserts are rewritten to keep production auto-increment IDs, and unordered result sets are handled when comparing outputs.
- Distributed replay workers with scheduled start times and speed factors reproduce concurrency and push capacity tests (e.g. +80% writes moved commit latency from ~6 ms to ~34 ms).
- A MySQL 5.7 to 8.0 replay found a query going from 0.03 s to 2.6 s, a regression synthetic benchmarks missed; captured data is encrypted and access-restricted.
- Postgres job queues: `SELECT ... FOR UPDATE SKIP LOCKED` lets multiple workers each claim a different row without a separate broker.
- Kubernetes put cgroup v1 into maintenance mode in v1.31; v2 (stable since v1.25) gives a unified hierarchy and better resource isolation.

## Worth learning next

- Shadow traffic / traffic replay for testing database and service upgrades.
- Building a Postgres-backed job queue in Node.js with SKIP LOCKED vs using BullMQ or SQS.
