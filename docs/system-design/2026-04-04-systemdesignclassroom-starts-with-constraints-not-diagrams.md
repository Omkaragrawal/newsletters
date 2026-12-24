---
title: "Good System Design Starts With Constraints, Not Diagrams, Not Tools"
source: "System Design Classroom"
date: 2026-04-04
topic: system-design
tags: [system-design-fundamentals, trade-offs, timeouts, retries, caching, postmortems]
link: "https://newsletter.systemdesignclassroom.com/p/most-engineers-learn-system-design-backwards"
gmail_thread: "19d58592b70e35a9"
---

## Summary

Raul Junco argues that many engineers learn system design backwards: tools and diagrams first (Kubernetes, microservices, queues), problems second. He proposes a learning order where each layer builds on the one below: requirements, then networks, databases, caching, queues and streams, load balancing, building a few classic systems yourself, and finally reading real postmortems. Each section frames the topic as a trade-off rather than a component, and the piece closes on the idea that the real design lives in the rules (source of truth, what may be stale, what retries, what is idempotent, what times out first), not in the boxes on the diagram.

## Key takeaways

- Timeouts must be ordered across layers: a 30-second client timeout behind a 15-second load balancer that retries leaves two requests in flight, and a payment can go through twice with nothing but 200s on the dashboard.
- Every requirement is a trade-off in disguise; the first skill is deciding what you are willing to sacrifice (read-heavy pushes toward caching, write-heavy toward coordination, bursty toward queues and backpressure, low latency makes each hop expensive).
- Many "scale" problems are data-access problems: a missing index, a skewed partition key, a primary serving too many reads. Reason about the read path and write path separately; writes need coordination and durability.
- Caching trades correctness for speed: ask what you are comfortable being wrong about, and for how long.
- Queues move complexity rather than remove it: duplicates, reordering, replay, tracing and idempotency all arrive with async processing.
- Adding app servers does not help when the database or a downstream dependency is the bottleneck; find where the pressure actually builds first.
- Build classic systems (rate limiter, URL shortener, chat, feed, notifications) to turn labels into constraints; a local in-memory rate limiter breaks across instances, a central Redis one adds a hop and a dependency.

## Links

- [Postmortem of database outage of January 31 (GitLab)](https://about.gitlab.com/blog/postmortem-of-database-outage-of-january-31) — The issue's pick for transparency: a detailed timeline of GitLab's database loss and clear lessons learned. (not read: fetch limit)
- [Slack's Incident on 2-22-22](https://slack.engineering/slacks-incident-on-2-22-22) — Recommended as a clear example of how a cascading failure unfolds in a complex system. (not read: fetch limit)
- [More details about the October 4 outage (Meta)](https://engineering.fb.com/2021/10/05/networking-traffic/outage-details) — Recommended for understanding a network failure at very large scale. (not read: fetch limit)
- [Post mortem on the Cloudflare Control Plane and Analytics outage](https://blog.cloudflare.com/post-mortem-on-cloudflare-control-plane-and-analytics-outage/) — Recommended for how it ties the outage's cause to recovery steps and follow-up fixes. (not read: fetch limit)
- [AWS Post-Event Summaries](https://aws.amazon.com/premiumsupport/technology/pes/) — AWS's collection of incident write-ups, useful for seeing how a large platform documents incidents consistently. (not read: fetch limit)

## Packages and tools

- [Cline](https://www.npmjs.com/package/cline) — CLI for the Cline coding agent; the sponsor slot pitches its Kanban view for orchestrating several coding agents (Claude Code, Codex) with task dependencies · area: ai-llm
- [Redis](https://github.com/redis/redis) — In-memory store used as the shared counter store for a distributed rate limiter · area: databases-orms

## Worth learning next

- Timeout budgets and retry policies across a Node.js service, its load balancer and its HTTP clients, plus idempotency keys for payment calls.
- Read and write path design: replicas, read-your-writes and partition-key choice.
- Reading postmortems regularly and extracting the failure mode behind each.

## Source

- Issue on the web: https://newsletter.systemdesignclassroom.com/p/most-engineers-learn-system-design-backwards
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19d58592b70e35a9)
