---
title: "How ZooKeeper Helps Solve Distributed ID Generation in Microservices"
source: "Pragmatic Engineer and Better Engineering"
date: 2026-10-01
topic: system-design
tags: [id-generation, zookeeper, distributed-systems, microservices]
link: "https://pragmaticengineers.substack.com/p/how-zookeeper-helps-solve-distributed"
gmail_thread: "1a0f68e7ba1450a6"
---

## Summary

A short walkthrough of generating unique 6-digit order IDs when an order service runs as several instances. Instead of letting instances collide and retry on the database's unique constraint, a coordinator (ZooKeeper) hands out non-overlapping ID ranges, and each instance then generates IDs locally. It covers instance failure, the database-sequence alternative and the hard limit of a 6-digit space.

## Key takeaways

- Range allocation: ZooKeeper is contacted only when an instance needs a new block (for example 100000 to 199999), never per ID, so it does not become a bottleneck.
- Track range ownership with ephemeral nodes; when a session expires the registration disappears, but a range must not be reassigned while the old instance could still be alive.
- Keep the database unique constraint as the final safety net even with range allocation.
- A plain database sequence is often good enough; range allocation trades fewer database round trips for extra failure-handling complexity.
- A 6-digit space holds only one million IDs, so separate a globally unique internal ID (UUID) from a short, reusable customer-facing order code.

## Packages and tools

- [Apache ZooKeeper](https://zookeeper.apache.org/) — Coordination service used here to assign non-overlapping ID ranges and track instance sessions with ephemeral nodes. · area: devops-infra

## Worth learning next

- Snowflake-style IDs and ULIDs as coordination-free alternatives
- Postgres sequences with `CACHE` for block allocation

## Source

- Issue on the web: https://pragmaticengineers.substack.com/p/how-zookeeper-helps-solve-distributed
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0f68e7ba1450a6)
