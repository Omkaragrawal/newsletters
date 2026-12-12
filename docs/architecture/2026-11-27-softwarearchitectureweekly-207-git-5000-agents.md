---
title: "Git for 5,000 Agents, OpenAI's Performance Factory, Traffic Mix Matters and more in Architecture Weekly #207"
source: "Architecture Weekly"
date: 2026-11-27
topic: architecture
tags: [case-study, distributed-systems, modular-monolith, durable-execution, testing]
link: "https://softwarearchitectureweekly.substack.com/p/git-for-5000-agents-openais-performance"
gmail_thread: "1a21d7cd6e974276"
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

## Links

- [Inside GitHub's new Git storage architecture](https://github.blog/engineering/architecture-optimization/inside-githubs-new-git-storage-architecture/) — GitHub's Project Rubicon rebuilds Git storage so that about 5,000 agents can push to one repository at 7,200 pushes per second. Objects can be written in parallel without coordination, packs live in Azure Blob Storage, refs go through a new log service called Ref-CAS, and storage scales separately from compute.
- [How OpenAI's Performance Factory keeps ChatGPT fast](https://openai.com/index/how-openai-performance-factory-keeps-chatgpt-fast/) — OpenAI runs Codex-driven workflows that pick up a regression alert, find the root cause, propose a fix for an engineer to review and then check recovery. In three months the regression workflow ran over 1,700 investigations and found root causes for more than 600 issues.
- [Traffic mix matters](https://brooker.co.za/blog/2026/11/18/workload-mix.html) — Marc Brooker shows with two simulations that skewed key access can lower throughput in a lock-based system yet raise it in a cache-backed one, so load tests are only useful if their traffic mix matches production.
- [Long-horizon agents and durable execution](https://martinfowler.com/articles/durable-execution-agents.html) — Explains how durable execution logs each external step and replays the program after a crash, letting agents run for days, and lists what the harness must still handle: duplicate actions, stale data, code changes, growing memory and injected text. The example is built on Temporal and Cloudflare Workflows.
- [Deterministic Simulation Testing](https://martinfowler.com/articles/deterministic-simulation-testing.html) — Makes distributed-system bugs reproducible by running everything on a single-threaded loop with a simulated clock, network and disk, shown with the Java library Tickloom, and discusses the design constraints this imposes.
- [Agoda Reduces API Code Review Time by 64% with Modular Architecture](https://www.infoq.com/news/2026/11/agoda-modular-monolith-framework/) — InfoQ on Agoda's modular monolith framework for its post-booking API: domain components, Data Mapper, typed builders and ArchUnit tests enforce boundaries, with 64% shorter median reviews and 34% faster first feedback.
- [When to Move from Single-Node Systems to Distributed Systems](https://www.scylladb.com/2026/11/23/when-to-move-distributed-systems-ddia/) — An excerpt from the second edition of Designing Data-Intensive Applications weighing the reasons to distribute (fault tolerance, scale, latency, elasticity, legal rules) against network failures, slower calls and harder debugging.
- [DoorDash Scales Dispatch 10x While Maintaining 99.99% Peak Availability](https://www.infoq.com/news/2026/11/doordash-dispatch-redesign/) — InfoQ on DoorDash replacing a monolithic dispatch optimiser with a stateful coordinator plus stateless compute workers, adding hybrid ML serving and reinforcement learning for assignment decisions.
- [Tech predictions for 2027 and beyond](https://www.allthingsdistributed.com/2026/11/tech-predictions-for-2027-and-beyond.html) — Werner Vogels predicts brain-inspired, more energy-efficient computing, agents doing continuous adversarial testing of software, data sovereignty as a design requirement, AI-assisted cures and everyday non-invasive brain interfaces.

### From the author

- [How to build a Software Factory and not screw up. Part 3: Doing things right](https://softwarearchitectureweekly.substack.com/p/how-to-build-a-software-factory-and-ce5) — The author's new post on keeping coding agents within architecture rules using architecture, conventions, ADR and anti-pattern documents plus a design review before any code.

## Packages and tools

- [Git](https://git-scm.com/) — Version control system whose storage GitHub re-engineered for agent-scale pushes. · area: devops-infra
- [Azure Blob Storage](https://azure.microsoft.com/en-us/products/storage/blobs) — Object storage holding Git packs in GitHub's new architecture. · area: devops-infra
- [Codex](https://openai.com/codex/) — OpenAI's coding agent that runs the Performance Factory investigations. · area: ai-llm
- [Temporal](https://temporal.io/) — Durable execution platform used for the long-running agent example. · area: messaging-queues
- [Cloudflare Workflows](https://developers.cloudflare.com/workflows/) — Cloudflare's durable execution engine, the second runtime in the agent example. · area: devops-infra
- [Tickloom](https://github.com/unmeshjoshi/tickloom) — Java library for deterministic, tick-driven simulation testing of distributed systems. · area: testing
- [ArchUnit](https://www.archunit.org/) — Java library for unit-testing architecture rules, used by Agoda to enforce module boundaries. · area: testing
- [Amazon Aurora DSQL](https://aws.amazon.com/rds/aurora/dsql/) — AWS distributed SQL database Brooker cites for optimistic concurrency that is less sensitive to workload mix. · area: databases-orms

## Worth learning next

- Temporal with the TypeScript SDK for long-running workflows and agents.
- Enforcing module boundaries in a Node.js modular monolith (dependency-cruiser, ESLint boundaries).
- Shadow-traffic migrations for rewriting a critical service.

## Source

- Issue on the web: https://softwarearchitectureweekly.substack.com/p/git-for-5000-agents-openais-performance
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a21d7cd6e974276)
