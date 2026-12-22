---
title: "Fencing Tokens"
source: "System Design Primer"
date: 2026-10-10
topic: system-design
tags: [distributed-locks, fencing-tokens, leases, consistency]
link: "https://systemdesignprimer.substack.com/p/fencing-tokens"
gmail_thread: "1a124f022e918297"
---

## Summary

A short explainer on fencing tokens: a leader paused for 40 seconds by GC loses its 15-second lease, the lock goes to someone else, and the old leader wakes up and writes anyway. Fencing tokens fix this by making every lock grant carry a monotonically increasing number that the storage layer checks. A fuller deep dive is promised for a later week.

## Key takeaways

- A lock service can't stop a paused ex-holder from writing after its lease expires; it has no visibility past the handoff.
- Each grant hands out a token one higher than the last (41, 42, 43); every write carries its token.
- The storage layer (DB, file store, queue) remembers the highest token seen and rejects writes with a lower one; without that check the lock is theatre.
- The same idea appears as etcd revisions, Kubernetes `resourceVersion` and Cloud Storage generation numbers.

## Links

- [Fencing Tokens](https://systemdesignprimer.substack.com/p/fencing-tokens) — The post itself; it has no outbound links.

## Packages and tools

- [etcd](https://etcd.io/) — Its revision numbers act as fencing tokens for leases and locks. · area: databases-orms

## Worth learning next

- Why Redis-based locks (Redlock) need fencing for correctness, and how to add a version check to writes in Postgres.
- Kubernetes optimistic concurrency with `resourceVersion`.

## Source

- Issue on the web: https://systemdesignprimer.substack.com/p/fencing-tokens
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a124f022e918297)
