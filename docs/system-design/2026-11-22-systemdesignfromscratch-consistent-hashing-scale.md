---
title: "System Design: Consistent Hashing @Scale"
source: "System Design From Scratch"
date: 2026-11-22
topic: system-design
tags: [consistent-hashing, sharding, scalability, databases]
link: "https://systemdesignfromscratch.org/p/system-design-consistent-hashing"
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

## Worth learning next

- Virtual nodes and rendezvous hashing as alternatives for key placement.
- Online resharding strategies for Postgres/MySQL (dual writes, backfill, cutover) on AWS RDS.
