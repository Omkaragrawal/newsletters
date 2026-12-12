---
title: "20 System Design Questions That Help You Avoid Overengineering"
source: "System Design Nuggets"
date: 2026-12-10
topic: architecture
tags: [overengineering, design-review, architecture-decisions, tradeoffs]
link: "https://designgurus.substack.com/p/before-you-add-a-cache-queue-or-service"
gmail_thread: "1a25e1f599e91087"
---

## Summary
Adding a cache, queue or service takes an afternoon. Owning it takes years of monitoring, patching, capacity planning and 3 AM debugging, and by the time its cost is obvious other things depend on it. The article offers 20 questions in six themes (need, alternatives, failure and data, operations and ownership, cost and lock-in, change and exit) to run as a design-review checklist before any new component goes in. The emailed portion details the hidden costs and the first questions on need and alternatives.

## Key takeaways
- Write down a component's hidden costs: failure modes, ops load, cognitive load, observability, security surface, money, coupling and skills.
- Name a concrete symptom and its impact (e.g. p95 latency on a specific page), not "scalability" or "best practice".
- Ask for measurements from production-like conditions, not intuition or one-off benchmarks.
- Estimate the cost of doing nothing, with a timeline. Separate today's bottleneck from hypothetical future scale.
- Check first whether an existing component (often the main database) can already do the job: queues, search, JSON and scheduled jobs are covered at most scales.
- Turn the questions into a scored one-page proposal template so reviews are repeatable.

## Links

- [20 System Design Questions That Help You Avoid Overengineering](https://designgurus.substack.com/p/before-you-add-a-cache-queue-or-service) — The article itself, which has no outbound links. The free part lists the hidden costs of a new component and the first five questions on need and alternatives, each with red flags; questions 6 to 20, the scoring approach and the proposal template are for paid subscribers.

## Worth learning next
- Architecture Decision Records (ADRs)
- Using Postgres as a queue (SKIP LOCKED) before adding a broker
- Capacity planning from growth data

## Source

- Issue on the web: https://designgurus.substack.com/p/before-you-add-a-cache-queue-or-service
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a25e1f599e91087)
