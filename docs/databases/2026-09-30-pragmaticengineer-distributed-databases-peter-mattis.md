---
title: "Distributed databases with Peter Mattis"
source: "The Pragmatic Engineer"
date: 2026-09-30
topic: databases
tags: [distributed-databases, cockroachdb, b-trees, lsm-trees, raft]
link: "https://newsletter.pragmaticengineer.com/p/distributed-databases-with-peter"
gmail_thread: "1a0f32c974806005"
---

## Summary

Podcast notes from a conversation with Cockroach Labs' co-founder and CTO (also a GIMP co-creator, formerly on Gmail and Google's storage team). Topics: B-trees in early Gmail's thread storage, Colossus cutting storage overhead with Reed-Solomon erasure coding instead of three full copies, "speed of light" latency numbers, replacing `std::map` with a B-tree and Go's map with a Swiss Table, why consensus needs at least three replicas, how Colossus's append-only design pushed Spanner and then CockroachDB toward LSM trees (RocksDB, later Pebble), and how AI brought him back to writing large volumes of production code. Includes sponsor blocks.

## Key takeaways

- B-trees beat red-black trees for in-memory maps too: fewer pointers and better cache locality make them smaller and faster.
- Consensus needs at least three replicas; with two, neither side knows whether the other received the last write after a crash. CockroachDB defaults to three, five for some system tables, with more replicas adding latency.
- Append-only storage favours LSM trees (writes appended to a log, then compacted); in-place-update storage suits B-trees.
- Erasure coding can increase redundancy while using less space than full replication.
- Keep latency napkin numbers in your head (in-zone round trips are now ~100 µs); sometimes the speed of light is the real bottleneck.
- Prediction: as agents improve, code review scrutiny will keep dropping; working with agents feels like running many experiments in parallel.

## Links

- [Distributed databases with Peter Mattis](https://newsletter.pragmaticengineer.com/p/distributed-databases-with-peter) — episode page with transcript and timestamps.
- [Colossus under the hood](https://cloud.google.com/blog/products/storage-data-transfer/a-peek-behind-colossus-googles-file-system) — Google's storage system overview (not read: from issue text).
- [Delay is Not an Option: Low Latency Routing in Space](https://discovery.ucl.ac.uk/id/eprint/10062262/7/Handley_hotnets.pdf) — paper on routing via satellite lasers (not read: from issue text).
- [The Ubiquitous B-Tree](https://dl.acm.org/doi/pdf/10.1145/356770.356776) — classic B-tree paper (not read: from issue text).
- [Paxos (Patterns of Distributed Systems)](https://martinfowler.com/articles/patterns-of-distributed-systems/paxos.html) — Paxos explained (not read: from issue text).
- [Raft is so fetch](https://www.cockroachlabs.com/blog/raft-is-so-fetch/) — a light explanation of Raft consensus (not read: from issue text).
- [Pushing software engineering limits with napkin math](https://newsletter.pragmaticengineer.com/p/pushing-software-engineering-limits) — related episode (not read: from issue text).

## Packages and tools

- [CockroachDB](https://www.cockroachlabs.com) — Distributed SQL database using Raft and range-based sharding. · area: databases-orms
- [RocksDB](https://rocksdb.org) — LSM-tree storage engine CockroachDB used early on. · area: databases-orms
- [Bazel](https://opensource.google/projects/bazel) — Google's build system discussed in the episode. · area: build-tooling

## Worth learning next

- How Raft log replication and leader leases work in CockroachDB ranges.
- LSM compaction strategies and write amplification.

## Source

- Issue on the web: https://newsletter.pragmaticengineer.com/p/distributed-databases-with-peter
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0f32c974806005)
