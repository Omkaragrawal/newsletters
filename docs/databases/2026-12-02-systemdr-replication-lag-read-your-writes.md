---
title: "Replication Lag: Why Users Can't See What They Just Saved"
source: "System Design Interview Roadmap (systemdr)"
date: 2026-12-02
topic: databases
tags: [replication, consistency, read-replicas, system-design-interview]
link: "https://systemdr.systemdrd.com/p/replication-lag-why-users-cant-see"
gmail_thread: "1a23774c5a7e6ac9"
---

## Summary

Explains why asynchronous read replicas make users see stale data right after a write, and the two guarantees that cover most user-visible problems: read-your-own-writes and monotonic reads. Uses Facebook's TAO as a real example of keeping the common path eventually consistent while giving the writer their own change immediately and offering a critical-read escape hatch.

## Key takeaways

- Lag cannot be zero with async replication; the design question is which reads may be stale (feeds, counts, other users' profiles) and which may not (own edits, balances, permissions).
- Read-your-writes options: route a user's reads to the leader for a window after they write; always read your own data from the leader; or return a replication-log position (version token) on write and only let followers answer once they have caught up to it.
- The version token is the most precise: free when replicas are caught up, falls back to the leader only when needed.
- Monotonic reads stop "time going backwards" across refreshes by pinning a user to one replica (e.g. hash of user ID).
- TAO updates the issuing follower cache synchronously on write, others asynchronously, and lets critical reads (e.g. auth checks) go to the master region.
- Monitor replica lag and stop routing reads to followers that fall too far behind.

## Links

- [TAO: Facebook's Distributed Data Store for the Social Graph (USENIX ATC 2013)](https://www.usenix.org/conference/atc13/technical-sessions/presentation/bronson) — USENIX page for the paper that introduces TAO, Facebook's geographically distributed store for the social graph with a simple object-and-association data model and API; it reports thousands of machines, many petabytes, and over a billion reads plus millions of writes per second. The article uses its consistency section: lag usually under a second, synchronous update of the writing follower tier, and critical reads routed to the master region.

## Worth learning next

- Implementing read-your-writes in a Node.js service with Postgres or Aurora replicas (LSN-based routing or sticky leader reads).
- Quorum reads/writes (N, R, W) and how DynamoDB's consistency options differ.

## Source

- Issue on the web: https://systemdr.systemdrd.com/p/replication-lag-why-users-cant-see
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a23774c5a7e6ac9)
