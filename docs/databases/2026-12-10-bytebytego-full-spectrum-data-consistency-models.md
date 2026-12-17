---
title: "The Full Spectrum Of Data Consistency Models"
source: "ByteByteGo"
date: 2026-12-10
topic: databases
tags: [consistency, eventual-consistency, linearizability, replication, distributed-systems]
link: "https://blog.bytebytego.com/p/the-full-spectrum-of-data-consistency"
gmail_thread: "1a260cdd1419ecae"
---

## Summary

A deep dive on consistency models as contracts for what an application may observe from replicated data. It frames every model along three dimensions (freshness, ordering, scope) and walks through eventual, linearizable, sequential and causal consistency, the four session guarantees and bounded staleness, each with a concrete example. It ends with why consistent single operations still need transactions and how to choose guarantees per operation.

## Key takeaways

- Choose guarantees per operation, not per database: a view counter can be eventual, a profile editor needs read-your-writes, comments need causal order, dashboards accept bounded staleness, and a seat or balance check needs linearizability or a transaction.
- Consistency is three separate dials: freshness (how stale), ordering (which relations every replica keeps) and scope (item, session, partition or transaction). They don't form a single ladder.
- Linearizable reads and writes still race as a pair: two buyers can both read "one seat left" and both book. Use an atomic conditional update or a serializable transaction.
- Session guarantees: read-your-writes, monotonic reads, monotonic writes and writes-follow-reads. "Monotonic" means never moving backwards through history, not values only rising.
- Causal consistency preserves cause-and-effect order but not freshness, and dependencies created outside the database (another service, a queue) must be carried along by the application.
- Check the whole request path: a cache, a dropped session token or an async search index can quietly break the guarantee the database gives.

## Links

- [The Full Spectrum Of Data Consistency Models](https://blog.bytebytego.com/p/the-full-spectrum-of-data-consistency) — The article itself (free this time through a sponsor); it has no outbound references and covers each model, session guarantees, bounded staleness, serializability and a per-operation selection guide.

## Worth learning next

- Implement read-your-writes on top of a Postgres primary/replica setup (route a session to the primary for N seconds after a write, or compare LSNs).
- Serializable vs strict serializable, and how DynamoDB conditional writes or Postgres `SELECT ... FOR UPDATE` solve the double-booking race.

## Source

- Issue on the web: https://blog.bytebytego.com/p/the-full-spectrum-of-data-consistency
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a260cdd1419ecae)
