---
title: "System Design: Consistent Hashing @Scale"
source: "System Design From Scratch"
date: 2026-11-22
topic: system-design
tags: [consistent-hashing, sharding, scalability, databases]
link: "https://systemdesignfromscratch.org/p/system-design-consistent-hashing"
gmail_thread: "1a202cf767d59dc6"
---

## Summary

Uses Booking.com's customer review system as the example for horizontally scaling a relational database. It explains why modulo-based shard routing breaks when shard counts change, how consistent hashing limits data movement, and how a monotonic resharding process plus gradual coordinator rollout avoids taking an availability zone down during migration.

## Key takeaways

- `id % NUM_SHARDS` routing remaps almost every key when the shard count changes, forcing a full reshard.
- Consistent hashing places servers and keys on a ring; adding a node only remaps about k/n keys (those in the new node's arc).
- Hotspots are handled with read replicas per writer shard and with virtual nodes for more even distribution.
- Monotonicity: during resharding, keys move only from old shards to new shards, never between old shards.
- Rollout: coordinators keep routing to old shards until data is copied, then learn the new scheme gradually (gossip), with the option to stay on the old scheme if metrics look bad.
- Start the request router as a library inside the app layer before splitting it into its own service.

## Links

- [Scaling our customer review system for peak traffic](https://medium.com/booking-com-development/scaling-our-customer-review-system-for-peak-traffic-cb19be434edf) — Booking.com's engineering write-up on adding about 50% more hardware to the review backend before a summer peak. It used jump consistent hashing so new shards came online gradually with a rollback path and no availability zone taken offline, and stresses observability and keeping fallbacks ready.
- [Consistent hashing](https://eli.thegreenplace.net/2025/consistent-hashing) — Eli Bendersky explains why modulo hashing remaps almost every key when nodes change, how a hash ring remaps only a small share, and how virtual nodes even out the load, with a Go implementation using binary search.
- [Consistent hashing video](https://youtu.be/ks7_E4n3_QM) — The author's video walkthrough of the same topic, offered for readers who prefer watching over reading. (not read: failed)
- [Sharding vs. partitioning: What's the difference?](https://planetscale.com/blog/sharding-vs-partitioning-whats-the-difference) — PlanetScale contrasts sharding (splitting data across servers by a shard key) with partitioning (splitting tables inside one server), weighing the pros and cons of each with MySQL and Vitess examples.

## Worth learning next

- Virtual nodes and rendezvous hashing as alternatives for key placement.
- Online resharding strategies for Postgres/MySQL (dual writes, backfill, cutover) on AWS RDS.

## Source

- Issue on the web: https://systemdesignfromscratch.org/p/system-design-consistent-hashing
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a202cf767d59dc6)
