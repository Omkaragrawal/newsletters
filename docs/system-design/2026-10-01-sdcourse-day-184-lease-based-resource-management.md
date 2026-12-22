---
title: "Day 184: Implement Lease-Based Resource Management"
source: "System Design Course"
date: 2026-10-01
topic: system-design
tags: [leases, fencing-tokens, distributed-locks, coordination]
link: "https://sdcourse.substack.com/p/day-184-implement-lease-based-resource"
gmail_thread: "1a0f6bc7481955a7"
---

## Summary

Day 184 of the log-processing system design course (consensus and coordination week) builds a lease manager: a service that grants time-bounded exclusive ownership of a resource and reclaims it automatically when the time runs out, even if the holder crashes. The hands-on part is a FastAPI service on SQLite with grant, renew, release and auto-expire plus a countdown dashboard. Free preview only; the email covers the concept and the fencing-token insight.

## Key takeaways

- A lock lasts until the holder lets go; a lease lasts until the clock says otherwise, so a crashed or partitioned holder cannot block a resource forever. Chubby, Kubernetes leader-election leases and etcd sessions all work this way.
- A holder paused longer than its TTL (GC pause, slow disk, frozen VM) can wake up and keep writing after the lease was re-granted, giving two writers.
- Fix it with fencing tokens: a monotonically increasing number issued with every grant and renewal, and the downstream resource rejects writes carrying a token lower than the highest it has seen.
- Leases fit shard leaders, compaction workers owning a segment and schedulers owning a batch job; service registries use them so instances vanish when they stop renewing.

## Worth learning next

- Kubernetes Lease objects and client-go leader election
- Implementing fencing tokens with a version column in PostgreSQL

## Source

- Issue on the web: https://sdcourse.substack.com/p/day-184-implement-lease-based-resource
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0f6bc7481955a7)
