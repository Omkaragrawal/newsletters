---
title: "Nightmare Mode for Disks, Agent Memory That Stays True, Lakebase Read Replicas and more in Architecture Weekly #208"
source: "Architecture Weekly"
date: 2026-12-07
topic: architecture
tags: [postgres, replication, resilience, agent-memory, testing]
link: "https://softwarearchitectureweekly.substack.com/p/nightmare-mode-for-disks-agent-memory"
gmail_thread: "1a250bb81de72d8d"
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

## Links

- [Nightmare mode: simulating disk failures](https://antithesis.com/blog/2026/nightmare-mode/) — Antithesis explains how it injects storage faults (power loss, torn writes, I/O errors and slow disks) into customers' systems, using LazyFS and its own filesystem Amnesia, and shows a bug this found in bbolt.
- [Your AI Agent Remembers Everything. That's the Problem.](https://newsletter.chainofthought.show/p/the-state-of-agent-memory-how-it) — Argues that agent memory fails less on storage than on staying correct over time; it contrasts working, episodic, semantic and procedural memory, describes a retain, recall, reuse and refine loop, and covers the "dreaming" consolidation jobs labs are adding.
- [Rethinking read replicas for the lakebase architecture](https://www.databricks.com/blog/rethinking-read-replicas-lakebase-architecture) — Databricks contrasts classic Postgres replicas, which copy all data and are slow to add, with Lakebase replicas that are just compute over one shared storage layer, so they start fast, autoscale, cost nothing when idle and add no storage cost.
- [Pattern Engineering: Leverage in the Agent Era](https://revyl.com/blog/pattern-engineering/) — Revyl splits the work into verification engineering (proving a change meets its requirements) and pattern engineering (designing conventions and setups that agents and new hires copy), with examples of a one-step environment setup.
- [Benchmarking AI Diagramming Tools](https://generativeprogrammer.com/p/benchmarking-ai-diagramming-tools) — Asks 16 tools for the same Kubernetes Deployment diagram from one prompt and compares accuracy, clarity and look, with Kiro used to coordinate the runs.
- [How Uber Validates Failover Resilience In Production](https://www.uber.com/us/en/blog/validating-production-failovers) — Uber's Muttloader shifts live traffic onto fewer instances with a traffic shifter and health monitor to check that services survive failover load, running thousands of unattended tests a month.
- [Stop Fighting Synchronous Replication: Meet WAIT FOR LSN - Part 3 - numbers, tuning and bugs](https://www.percona.com/blog/stop-fighting-synchronous-replication-meet-wait-for-lsn-part-3-numbers-tuning-and-bugs/) — Load tests of PostgreSQL 19's WAIT FOR LSN show it can match synchronous replication throughput when tuned while keeping the primary from hanging, and report two bugs, one a stall at WAL page boundaries fixed in 19.1.
- [A beginner's guide to Local AI with Inkling, Qwen, and Unsloth](https://www.gpupartner.com/blog/beginners-guide-local-ai-inkling-qwen-unsloth) — A step-by-step guide to running a private chat model on a Windows PC with Unsloth Desktop, choosing a quantised Inkling or Qwen model that fits the GPU's memory and sharing it on the home network.

### From the author

- [How to build a Software Factory and not screw up. Part 3: Doing things right](https://softwarearchitectureweekly.substack.com/p/how-to-build-a-software-factory-and-ce5) — The author's post on giving coding agents architecture, conventions, ADR and anti-pattern documents and requiring an approved design before code.

## Packages and tools

- [Amnesia](https://antithesis.com/blog/2026/nightmare-mode/) — Antithesis's Rust FUSE filesystem that emulates the page cache and injects lost writes, torn writes and fsync errors. · area: testing
- [LazyFS](https://github.com/dsrhaslab/lazyfs) — FUSE filesystem that keeps its own page cache so tests can drop unsynced data. · area: testing
- [libfuse](https://github.com/libfuse/libfuse) — Library for writing Linux filesystems in user space, the base for both fault-injecting filesystems. · area: utilities
- [bbolt](https://github.com/etcd-io/bbolt) — Embedded Go key-value store in which the disk-fault testing found a bug. · area: databases-orms
- [PostgreSQL](https://www.postgresql.org/) — Version 19 adds WAIT FOR LSN so a replica read can wait until a given commit is replayed. · area: databases-orms
- [Lakebase](https://www.databricks.com/blog/rethinking-read-replicas-lakebase-architecture) — Databricks' Postgres service with separated storage and compute-only read replicas. · area: databases-orms
- [Unsloth](https://github.com/unslothai/unsloth) — Tooling for fine-tuning and running open models locally, used through Unsloth Desktop in the guide. · area: ai-llm
- [Qwen](https://github.com/QwenLM) — Alibaba's open-weight model family suggested for local use. · area: ai-llm
- [Inkling](https://thinkingmachines.ai/news/inkling-2-small/) — Thinking Machines' open model family, offered in the guide as a local option. · area: ai-llm
- [Kiro](https://kiro.dev/) — AWS's agentic IDE used to coordinate the diagramming benchmark. · area: ai-llm

## Worth learning next

- Read-your-writes strategies with Postgres replicas behind a Node.js API (LSN tracking, sticky primary reads).
- Capacity and failover testing for services on Kubernetes.
- Writing an Architecture.md / conventions file that coding agents follow.

## Source

- Issue on the web: https://softwarearchitectureweekly.substack.com/p/nightmare-mode-for-disks-agent-memory
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a250bb81de72d8d)
