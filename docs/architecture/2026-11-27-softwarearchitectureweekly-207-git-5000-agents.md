---
title: "Git for 5,000 Agents, OpenAI's Performance Factory, Traffic Mix Matters and more in Architecture Weekly #207"
source: "Architecture Weekly"
date: 2026-11-27
topic: architecture
tags: [case-study, distributed-systems, modular-monolith, durable-execution, testing]
link: "https://softwarearchitectureweekly.substack.com/p/git-for-5000-agents-openais-performance"
---

## Summary

A curated architecture digest. Highlights include GitHub's new Git storage design for thousands of concurrent agents, OpenAI's agent-driven performance investigation loop, and Marc Brooker's simulations showing that benchmark traffic mix can flip results. Follow-ups cover durable execution for long-running agents, deterministic simulation testing, Agoda's modular monolith enforced by architecture tests, when to go distributed (from the second edition of DDIA), and DoorDash's dispatch rewrite.

## Key takeaways

- GitHub: Git objects are immutable and content-addressed, so only ref updates need agreement; packs go to blob storage, refs to a small replicated compare-and-swap log, and replicas become disposable compute with local cache (5,000 agents, 7,200 pushes/s to one repo).
- OpenAI's performance loop: alert, agent investigates and writes findings, proposes a fix for human review, a second agent verifies latency returned to baseline; it worked only after the perf team's know-how was captured as a reusable skill (context first, automation second).
- The same key skew kills throughput behind a lock table but helps behind a cache; always ask whether a benchmark's workload looks like production.
- Durable execution (Temporal, Cloudflare Workflows) records results of external side-effecting steps and replays, but doesn't solve a world that changed while waiting or code changing under a running task.
- Deterministic simulation testing replaces clock, network and disk with simulated versions driven by one seeded loop, so distributed bugs become reproducible tests.
- Agoda split a large API by business domain and enforced boundaries with ArchUnit tests, cutting median review time from 3 hours to 1.
- DoorDash scaled dispatch 10x by splitting a stateful coordinator from stateless workers, sharding by geography and running in shadow mode before cutover.

## Worth learning next

- Temporal with the TypeScript SDK for long-running workflows and agents.
- Enforcing module boundaries in a Node.js modular monolith (dependency-cruiser, ESLint boundaries).
- Shadow-traffic migrations for rewriting a critical service.
