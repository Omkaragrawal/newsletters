---
title: "Nightmare Mode for Disks, Agent Memory That Stays True, Lakebase Read Replicas and more in Architecture Weekly #208"
source: "Architecture Weekly"
date: 2026-12-07
topic: architecture
tags: [postgres, replication, resilience, agent-memory, testing]
link: "https://softwarearchitectureweekly.substack.com/p/nightmare-mode-for-disks-agent-memory"
---

## Summary

A curated architecture digest. Highlights: Antithesis simulating disk failures with a custom filesystem, keeping AI agent memory relevant over time, and how separating compute from storage makes Postgres read replicas near-instant. Follow-ups cover Uber's production failover testing, Postgres 19's WAIT FOR LSN, "pattern engineering" for coding agents, a benchmark of AI diagramming tools, and running local LLMs.

## Key takeaways

- Antithesis built "Amnesia", a Rust FUSE filesystem that emulates the page cache and can drop unsynced data, tear writes, fail fsync with EIO and reorder operations; worth knowing if you persist anything you can't lose.
- Agent memory is easy to add but degrades; it needs reconciliation jobs (the agent equivalent of "dreaming") to stay accurate.
- Classic RDS replicas are full machine clones (snapshot, volume, WAL catch-up); with separated storage (WAL replicated via Paxos safekeepers, pageservers serving any LSN) a replica is just another read-only compute, ready in seconds and able to scale to zero.
- Uber's Muttloader drains live traffic onto fewer instances via its service mesh with a PID controller and aborts on early signals like rising queue latency; about 2,000 tests a month on ~500 services found 39 critical services that would have failed holiday failover. Stateful storage still can't be tested this way.
- Postgres 19 `WAIT FOR LSN` lets you commit asynchronously and wait on the replica only when you need read-your-writes; without waiting, replica reads missed fresh rows 95% of the time in the test, and even synchronous replication missed a few because flushed is not replayed.
- Agents copy existing code patterns, so curating patterns (Architecture.md, Conventions.md, ADRs) has outsized leverage alongside verification loops.

## Worth learning next

- Read-your-writes strategies with Postgres replicas behind a Node.js API (LSN tracking, sticky primary reads).
- Capacity and failover testing for services on Kubernetes.
- Writing an Architecture.md / conventions file that coding agents follow.
