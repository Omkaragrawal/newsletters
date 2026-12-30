---
title: "Why AI Agents Break in Production: 15 Principles That Prevent It"
source: "System Design Nuggets"
date: 2026-12-24
topic: ai-engineering
tags: [ai-agents, idempotency, durable-execution, distributed-systems, llm-cost]
link: "https://designgurus.substack.com/p/15-principles-for-running-agents"
gmail_thread: "1a2a900b40a37de5"
---

## Summary

A guide to running long-lived AI agents in production, framed by an invoice-processing agent that passed every test and then, in its second week, lost track of whether an invoice was paid after a restart, searched for the same missing purchase order 60 times, and cost more per invoice than manual work. The argument is that the model was fine and the system around it was missing. The 15 principles are grouped by where agents fail: state, retries, tool calls and cost. The email carries the first three principles (all on state), each with its trade-off; the rest are in the full post.

## Key takeaways

- An agent is not a request: it runs for minutes or days, chooses its own next step and changes things in the real world, so it needs durable state, not a loop inside one process. Give every run a database row (ID, goal, status, current step, money spent) and treat the process as a replaceable worker that moves the run forward.
- Record the prompt and tool versions each run started with, so a three-day run isn't silently switched to new rules halfway; the per-step database write is negligible next to a model call.
- Save intent before acting, then the result ("will pay invoice 204, key pay-204" → call with that idempotency key → "done, payment 9913"). A "will" with no "done" tells a restarted worker the outcome is unknown and must be checked before anything else. Only side-effecting steps need this.
- Let one worker own a run with a short lease (for example 60 seconds) renewed from a background timer so slow model calls don't lose it, and bump a version number on each claim so a stale worker's late write is rejected (a fencing token).
- "How many runs are waiting for approval?" becomes a simple query once runs are records.

## Links

- [Why AI Agents Break in Production: 15 Principles That Prevent It](https://designgurus.substack.com/p/15-principles-for-running-agents) — The full post with all 15 principles on state, retries, tool calls and cost, plus interview phrasing; the email has no other content links. (not read: from issue text)

## Worth learning next

- Durable execution engines (Temporal-style workflows) as a ready-made version of run records, intent logs and leases for agent loops.
- Implement a lease with a fencing token in Postgres (`UPDATE ... WHERE version = $n`) for a Node.js worker pool.
- Idempotency keys on payment and webhook calls, the same pattern the intent log relies on.

## Source

- Issue on the web: https://designgurus.substack.com/p/15-principles-for-running-agents
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a2a900b40a37de5)
