---
title: "Distributed SQL: Spanner TrueTime vs. HLC"
source: "System Design Primer"
date: 2026-12-30
topic: databases
tags: [distributed-sql, clocks, spanner, consistency, distributed-systems]
link: "https://systemdesignprimer.substack.com/p/distributed-sql-spanner-truetime"
gmail_thread: "1a2c536e897a3218"
---

## Summary

A lesson on how distributed SQL databases order transactions when every clock is slightly wrong, contrasting Spanner (better clocks plus an explicit error bound) with CockroachDB (ordinary clocks plus hybrid logical clocks tracking cause and effect in software). The email explains why clock skew breaks ordering, defines external consistency, and walks through TrueTime's interval API and commit wait; the HLC half and the comparison of where each design's costs land are cut off and live in the full (starred) lesson. Partial note.

## Key takeaways

- Clock error is unavoidable, so the design question is what to do about it: Spanner pays in hardware and commit latency, CockroachDB pays in software complexity, and where the cost lands decides what breaks at 3 a.m.
- Quartz clocks drift and NTP corrects them over a network with variable delay, so cloud fleets disagree by anywhere from well under a millisecond to tens of milliseconds, with spikes; a write stamped 10:00:00.005 on one node can appear after a later write stamped 10:00:00.002 on a slow node.
- External consistency is the guarantee to want: if transaction 1 finishes before transaction 2 starts in real time, it gets the smaller timestamp (a transfer followed by a balance check must not show old money).
- TrueTime's `TT.now()` returns an interval [earliest, latest] guaranteed to contain real time, backed by GPS receivers and atomic clocks polled about every 30 seconds; between polls the interval widens assuming worst-case drift of about 200 µs per second, keeping uncertainty in single-digit milliseconds.
- Commit wait: pick commit timestamp s = latest edge, then wait until earliest edge passes s before releasing locks and acknowledging. By the time anyone sees the commit, s is in the past on every clock, so later transactions get bigger timestamps. Spanner never knows the exact time; it knows its uncertainty and waits it out.

## Links

- [Distributed SQL: Spanner TrueTime vs. HLC](https://systemdesignprimer.substack.com/p/distributed-sql-spanner-truetime) — The full lesson, including the hybrid logical clock half; it follows the series' MVCC lesson. The email has no other content links. (not read: from issue text)

## Packages and tools

- [Google Cloud Spanner](https://cloud.google.com/spanner) — Distributed SQL database using TrueTime and commit wait for external consistency. · area: databases-orms
- [CockroachDB](https://www.cockroachlabs.com/) — Distributed SQL database using hybrid logical clocks on ordinary NTP-synced servers. · area: databases-orms

## Worth learning next

- Hybrid logical clocks: how they combine physical time with a logical counter, and CockroachDB's uncertainty intervals and read restarts.
- How clock skew limits ordering across services you run yourself (for example comparing timestamps from two Postgres instances or Kafka producers).

## Source

- Issue on the web: https://systemdesignprimer.substack.com/p/distributed-sql-spanner-truetime
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a2c536e897a3218)
