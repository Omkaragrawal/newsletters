---
title: "System Design: Google Docs"
source: "Better Engineering"
date: 2026-10-30
topic: system-design
tags: [system-design, websockets, crdt, pub-sub, interview-prep]
link: "https://betterengineers.substack.com/p/system-design-google-docs"
gmail_thread: "1a18cbb05882616a"
---

## Summary

A full interview-style design of a real-time collaborative editor like Google Docs. It covers requirements, estimates, entities, a REST plus WebSocket API, the high-level design and a deep dive. The main problem is merging concurrent edits so every client ends up with the same document, with edits showing in under 100ms. At about 2 million operations per second at peak, writing each keystroke as a database row is ruled out. The answer is a per-document sequencing service using Operational Transformation (OT), an append-only operation log with periodic snapshots, and pub/sub fan-out to WebSocket gateways.

## Key takeaways

- Estimates drive the design: about 1M concurrent editors times about 2 ops/sec gives about 2M ops/sec. Storing the full op history naively can be 10–100x the document size, so periodic snapshots are needed.
- Clients send each op with the `baseRevision` it was computed against and a `clientOpId` for idempotent retries. The server is the single authority that transforms the op against concurrent ones and assigns the next monotonic revision.
- OT's `transform(opA, opB)` shifts positions so concurrent edits give the same result in any order. Clients mirror this by transforming their own pending ops against incoming remote ops. CRDTs merge without a central server but carry per-character metadata and tombstones. With a server in the loop anyway, OT is the defensible interview choice.
- Each document is owned by one collaboration instance (consistent hashing on documentId) that holds in-memory state. On failover a new owner loads the latest snapshot and replays the log. Results fan out to stateless gateways over pub/sub (Redis or Kafka keyed by documentId).
- The durable path is an append-only, batched op log, written before an op is confirmed. Snapshots every N ops keep load and failover times bounded.
- Presence and cursors are ephemeral: kept in Redis on a separate channel and never written to the durable log.
- For hot documents, separate cheap sequencing from high fan-out, and move read-only viewers to snapshot polling or a slower update channel.

## Links

- [System Design in a Hurry: Delivery Framework, functional requirements](https://www.hellointerview.com/learn/system-design/in-a-hurry/delivery#1-functional-requirements) — Hello Interview's guide to pacing a system design interview through requirements, core entities, API, optional data flow, high-level design and deep dives; this anchor covers listing the core features the system must support.
- [System Design in a Hurry: Delivery Framework, non-functional requirements](https://www.hellointerview.com/learn/system-design/in-a-hurry/delivery#2-non-functional-requirements) — Same guide, section on stating the quality attributes (latency, consistency, scale, durability) that shape the design, which the issue mirrors in its own requirements list.

## Packages and tools

- [Redis](https://redis.io/) — In-memory store suggested for the presence service and as one option for the pub/sub layer that fans out operations to gateways. · area: databases-orms
- [Apache Kafka](https://kafka.apache.org/) — Log-based broker named as a pub/sub option keyed by document ID and as the model for the append-only operation log. · area: messaging-queues

## Worth learning next

- Building WebSocket gateways in Node.js that scale horizontally, using Redis pub/sub or Kafka to fan out per-document messages across instances.
- Kafka as an append-only per-key operation log: partitioning by documentId, ordering guarantees and log compaction alongside snapshots.
- Trying a CRDT library such as Yjs or Automerge with a Node.js sync server, to compare it with OT in practice.

## Source

- Issue on the web: https://betterengineers.substack.com/p/system-design-google-docs
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a18cbb05882616a)
