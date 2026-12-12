---
title: "How Top AI Teams Scale to 1,000+ Agents"
source: "Daily Dose of Data Science"
date: 2026-11-13
topic: ai-engineering
tags: [multi-agent, agent-memory, concurrency, lost-update, coding-agents]
link: "https://blog.dailydoseofds.com/p/how-top-ai-teams-scale-to-1000-agents"
gmail_thread: "1a1d1f67fb4f97c7"
---

## Summary

Explains why multi-agent systems that share memory silently lose work: agents do read-modify-write on whole records, so a slower agent's save overwrites a faster one's update (the classic lost-update anomaly). It compares the usual fixes (single writer, locks/optimistic versioning, last-write-wins) and then walks through Omnigraph, an open-source graph database that applies Git's branch/diff/merge model to agent memory, using Claude Code and Codex writing in parallel.

## Key takeaways

- "Writes stay single-threaded": many agents can reason in parallel, but uncoordinated shared writes cause lost updates with no error on either side.
- Agents are worse than humans here because they write back the entire record they read earlier, resetting fields others changed in the meantime.
- Single writer is correct but caps throughput; locks and optimistic version checks guard only one record at a time and give no reviewable diff or audit trail; last-write-wins is fast and wrong.
- A versioned model gives each agent an isolated branch, a diff of a multi-record change, a merge checked against the merge base (rejecting divergent updates on the same record), and history with snapshot reads.
- Per-record conflict detection can raise false alarms when different fields change; a retry is cheaper than a stale fact silently landing in memory.
- Enforce review with identity and policy: per-agent tokens plus a policy (Cedar) that lets agents write only to their branches and only a reviewer merge to main.

## Links

- [Rowboat](https://github.com/rowboatlabs/rowboat) — Apache-2.0 open-source AI coworker with memory that bundles email, notes, a browser, a whiteboard and meeting notes, stores everything locally as Markdown and builds a backlinked knowledge graph; its Spaces feature lets each teammate's local assistant post results to a shared server while private data stays on each machine.
- [Omnigraph](https://github.com/ModernRelay/omnigraph) — MIT-licensed graph database written in Rust that keeps data on object storage such as S3 in the Lance format; agents write to isolated Git-style branches that are merged after review, with a typed schema and Cedar policies guarding every write.

## Packages and tools

- [Rowboat](https://github.com/rowboatlabs/rowboat) — Open-source local-first AI coworker with memory and team collaboration, featured in the opener · area: ai-llm
- [Omnigraph](https://github.com/ModernRelay/omnigraph) — Rust graph database for shared agent memory with branch, diff, merge and snapshot reads; ships an omnigraph-server · area: databases-orms
- [Claude Code](https://github.com/anthropics/claude-code) — Anthropic's terminal coding agent, used to generate the test code in the experiment · area: ai-llm
- [Codex](https://github.com/openai/codex) — OpenAI's coding agent CLI, one of the agents used alongside Claude Code · area: ai-llm
- [Hermes Agent](https://github.com/NousResearch/hermes-agent) — Open-source agent from Nous Research, named among the agents that can plug into the setup · area: ai-llm
- [Cedar](https://www.cedarpolicy.com) — Policy language used to restrict agents to their own branches and let only a reviewer merge to main · area: security
- [PostHog](https://posthog.com) — Product analytics platform, named in the Rowboat section · area: observability
- [Git](https://git-scm.com) — Version control system whose branch/diff/merge model Omnigraph borrows for agent memory · area: utilities
- [Redis](https://redis.io) — In-memory data store, mentioned as a common shared-memory backend that offers only per-record locking · area: databases-orms
- [PostgreSQL](https://www.postgresql.org) — Relational database, mentioned as a usual shared store where optimistic version checks guard one record at a time · area: databases-orms

## Worth learning next

- Optimistic concurrency control with version columns in Postgres from a Node.js service.
- Designing shared state for multi-agent workflows (event sourcing vs versioned documents).

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/how-top-ai-teams-scale-to-1000-agents
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a1d1f67fb4f97c7)
