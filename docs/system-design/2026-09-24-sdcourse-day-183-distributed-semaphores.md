---
title: "Day 183: Distributed Semaphores — Resource Limiting Across Components"
source: "sdcourse (System Design Course with Java)"
date: 2026-09-24
topic: system-design
tags: [semaphores, concurrency, rate-limiting, distributed-systems, coordination]
link: "https://sdcourse.substack.com/p/day-183-distributed-semaphores-resource"
gmail_thread: "1a0d29026381af52"
---

## Summary

A hands-on lesson building a distributed semaphore service that caps how many log-processing workers may hit a shared resource at once. It uses an HTTP API (FastAPI) over SQLite in WAL mode with atomic acquire/release, TTL-based permit expiry, a waiter queue and an event log, plus a dashboard. The email shows the problem and architecture; the build steps are on the web post (preview only).

## Key takeaways

- Use a distributed semaphore (a counting gate) when healthy workers would overload a shared dependency such as a database: only N proceed, others wait or time out.
- A semaphore bounds concurrency; a lock is the special case N = 1.
- Make acquire one atomic transaction: evict expired permits, count current holders, insert only if count is below capacity.
- Give permits a TTL so a crashed holder cannot leak a slot forever.
- The same idea throttles Bigtable compactions, Elasticsearch shard recovery and Kafka partition reassignment, according to the post.

## Links

- [Day 183: Distributed Semaphores](https://sdcourse.substack.com/p/day-183-distributed-semaphores-resource) — Full lesson with code (not read: from issue text).

## Packages and tools

- [FastAPI](https://fastapi.tiangolo.com) — Python web framework used for the semaphore HTTP service · area: web-frameworks
- [SQLite](https://www.sqlite.org) — Embedded database in WAL mode holding permits and waiters · area: databases-orms

## Worth learning next

- Build the same semaphore on Redis (sorted set with expiry scores) for a Node.js worker pool.

## Source

- Issue on the web: https://sdcourse.substack.com/p/day-183-distributed-semaphores-resource
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0d29026381af52)
