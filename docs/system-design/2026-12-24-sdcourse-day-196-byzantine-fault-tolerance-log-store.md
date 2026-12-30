---
title: "Day 196: Byzantine Fault Tolerance — A Log Store That Survives a Lying Node"
source: "System Design Course"
date: 2026-12-24
topic: system-design
tags: [consensus, fault-tolerance, distributed-systems, replication]
link: "https://sdcourse.substack.com/p/day-196-byzantine-fault-tolerance"
gmail_thread: "1a2a72d072f88e50"
---

## Summary

Moves from crash faults (the previous day's phi-accrual detector assumes a broken node goes silent) to Byzantine faults, where a node stays alive and well-formed but sends wrong data. It opens with the 2008 Amazon S3 outage caused by gossip messages with single flipped bits that still parsed. The lesson builds a 4-replica log store running PBFT with Ed25519-signed messages, a client gateway that waits for matching replies, primary replacement on silence or equivocation, and a dashboard to inject misbehaviour, including two colluding liars to show where the guarantee ends. The email cuts off partway (paid section).

## Key takeaways

- Tolerating f lying nodes needs n = 3f + 1 replicas (4 for f = 1), versus 2f + 1 for crash-only Raft: you can only wait for n − f replies and liars may hide among them, so honest replies must still outnumber them (n − 2f > f). Three servers labelled "BFT" give no protection at all.
- Two quorums do the work: commit needs 2f + 1 matching votes (any two groups of 3 out of 4 share an honest node that won't vote twice), and a client needs f + 1 matching replies so one liar can't fake an answer alone.
- PBFT orders each entry in three rounds: PRE-PREPARE (primary, chosen as view mod n, assigns the slot), PREPARE (makes the order unique within a view) and COMMIT (makes it survive a change of primary). Skipping commit lets a new primary overwrite a slot someone already executed.
- Sign every message (Ed25519) so no node can impersonate another or alter a client's entry, and keep the log as a hash chain, sha256(prev | seq | digest), so honest replicas at the same height must hold identical chains, which is easy to check.
- Implementation detail that removes a class of bugs: one single-threaded inbox worker per replica and one FIFO sender per peer link, so a commit can never arrive before its pre-prepare.

## Links

- [Day 196: Byzantine Fault Tolerance](https://sdcourse.substack.com/p/day-196-byzantine-fault-tolerance) — The lesson itself; the email stops after the log-pipeline section. (not read: from issue text)
- Practical Byzantine Fault Tolerance (Castro & Liskov, 1999) — The PBFT protocol the lesson implements. (not read: from issue text; no link in issue)
- Amazon S3 outage of July 20, 2008 — Gossip messages with single flipped bits that still parsed took S3 down for hours. (not read: from issue text; no link in issue)

## Packages and tools

- [Ed25519](https://ed25519.cr.yp.to/) — Public-key signature scheme used to sign every protocol message. · area: security

## Worth learning next

- PBFT view changes and how leader election (the next lesson) plugs into them.
- Where Byzantine tolerance actually matters in backend work (multi-party ledgers, blockchains, untrusted replicas) versus where crash-fault Raft or Kafka's ISR model is enough, plus checksums against silent corruption.

## Source

- Issue on the web: https://sdcourse.substack.com/p/day-196-byzantine-fault-tolerance
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a2a72d072f88e50)
