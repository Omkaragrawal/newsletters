---
title: "How Top AI Teams Scale to 1,000+ Agents"
source: "Daily Dose of Data Science"
date: 2026-11-13
topic: ai-engineering
tags: [multi-agent, agent-memory, concurrency, lost-update, coding-agents]
link: "https://blog.dailydoseofds.com/p/how-top-ai-teams-scale-to-1000-agents"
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

## Worth learning next

- Optimistic concurrency control with version columns in Postgres from a Node.js service.
- Designing shared state for multi-agent workflows (event sourcing vs versioned documents).
