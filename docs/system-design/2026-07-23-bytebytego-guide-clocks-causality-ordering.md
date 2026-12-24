---
title: "A Beginner's Guide to Clocks, Causality, and Ordering in Distributed Systems"
source: "ByteByteGo"
date: 2026-07-23
topic: system-design
tags: [distributed-systems, clock-skew, causal-ordering, vector-clocks, spanner]
link: "https://blog.bytebytego.com/p/a-beginners-guide-to-clocks-causality"
gmail_thread: "19f8f9d0bb509230"
---

## Summary

Explains why ordering events is hard once work spans machines: each node has its own drifting hardware clock and NTP narrows the gap but never closes it. When correctness depends on order, comparing wall-clock timestamps can silently lose newer writes, put effects before causes in merged logs, or act on stale authorisation. The full article goes on to happened-before, logical and vector clocks, hybrid logical clocks and how Spanner orders events globally. Partial note: the email carries only the introduction and outline; the body is for paid subscribers.

## Key takeaways

- Never order cross-machine events by wall-clock timestamps alone: with last-write-wins, a node whose clock runs fast can make an older write "win" and the newer one vanishes with no error.
- Logs merged from several machines can show an effect before its cause, so add causal or trace IDs rather than trusting timestamps when debugging.
- Order-dependent checks (grant access only after the change that authorised it) can act on stale data if they rely on timestamps.
- Some pairs of events have no defined order (they are concurrent); logical clocks capture happened-before, vector clocks can also detect concurrency, and hybrid logical clocks keep a link to physical time.
- Spanner is the reference design for ordering at global scale (bounded clock uncertainty plus waiting it out).

## Links

- [Full article](https://blog.bytebytego.com/p/a-beginners-guide-to-clocks-causality) — Covers clock drift and NTP limits, happened-before, Lamport and vector clocks, hybrid logical clocks and Spanner. (not read: paywall)

## Packages and tools

- [NTP](https://www.ntp.org/) — Network Time Protocol for synchronising machine clocks; reduces but can't remove skew. · area: devops-infra
- [Google Spanner](https://cloud.google.com/spanner) — Globally distributed database that orders transactions across regions using bounded clock uncertainty. · area: databases-orms

## Worth learning next

- Lamport clocks vs vector clocks vs hybrid logical clocks, and which databases use each (Cassandra LWW, DynamoDB, CockroachDB HLC).
- How Kafka gives per-partition ordering and why cross-partition ordering needs a key design or a sequencer.

## Source

- Issue on the web: https://blog.bytebytego.com/p/a-beginners-guide-to-clocks-causality
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19f8f9d0bb509230)
