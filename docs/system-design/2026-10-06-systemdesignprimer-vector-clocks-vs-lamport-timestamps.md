---
title: "Vector Clocks vs. Lamport Timestamps"
source: "System Design Primer"
date: 2026-10-06
topic: system-design
tags: [vector-clocks, lamport-timestamps, causal-ordering, conflict-resolution, replication]
link: "https://systemdesignprimer.substack.com/p/vector-clocks-vs-lamport-timestamps"
gmail_thread: "1a1105b42134ad1b"
---

## Summary

A short explainer on why wall-clock time cannot order concurrent writes on two replicas, and how Lamport timestamps and vector clocks differ. It is a teaser; the full deep dive on causal ordering and Dynamo-style version vectors is promised for Week 9.

## Key takeaways

- NTP drift can put clocks 50–100 ms apart, so two writes 40 ms apart on different replicas cannot be ordered by wall time; picking the wrong one silently overwrites a real change.
- Lamport timestamps use one counter per node that grows with every message: if A caused B, A's number is smaller. But two independent events can get the same number, and Lamport clocks cannot tell you they were concurrent.
- Vector clocks keep one counter per node and compare arrays, so "incomparable" becomes a detectable state.
- Vector clocks deliberately refuse a total order: incomparable vectors mean the writes were concurrent, and the right move is to keep or merge both rather than pick a winner.
- Check whether your conflict resolution distinguishes "happened after" from "happened independently".

## Worth learning next

- Dynamo-style version vectors and sibling resolution (as in Riak)
- Last-write-wins versus CRDT merges for replicated data

## Source

- Issue on the web: https://systemdesignprimer.substack.com/p/vector-clocks-vs-lamport-timestamps
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a1105b42134ad1b)
