---
title: "Security Breaks in the Gaps Between Your Reviews"
source: "Daily Dose of Data Science"
date: 2026-11-17
topic: security
tags: [idor, access-control, microservices, code-review, ai-agents]
link: "https://blog.dailydoseofds.com/p/security-breaks-in-the-gaps-between"
gmail_thread: "1a1e69b5dc624682"
---

## Summary

The issue opens with a summary of the architecture for always-on agents (event inbox, timers, memory, permissions, outbox), then runs a sponsored test of cross-service access-control bugs. Two FastAPI services were built with a coding agent: a gateway that authenticates and forwards a user id header, and an orders service that trusted it. Removing the ownership check created an IDOR, and the piece walks through catching it in existing code, at PR time, in a refactor, and after a push that skipped review.

## Key takeaways

- The riskiest access-control bugs live between services: the gateway authenticates, but the downstream service must still check resource ownership.
- Pattern echoes the Next.js middleware bypass (CVE-2025-29927): an internal header (x-middleware-subrequest) was trusted without checking where it came from.
- Gateways forwarding identity in headers must strip any client-supplied copy and overwrite it with the authenticated id.
- Put ownership checks inside the database query, and return the same 404 for "not yours" and "does not exist" so attackers cannot enumerate ids.
- Make a security check a required status check in branch protection; a failing check alone does not block merges.
- Always-on agents: route webhooks, timers and messages through a durable deduplicated inbox with one worker, keep memory in durable storage, inject credentials through a proxy, and use deferred tool calls for human approval.

## Links

- [Alook](https://github.com/alookai/alook) — Apache-2.0 project for multi-agent collaboration where people and AI coding agents share chat rooms; each agent runs on its owner's machine but gets a persistent identity teammates can message, and it connects existing agents such as Claude Code, Codex and Cursor rather than shipping its own models.

## Packages and tools

- [Alook](https://github.com/alookai/alook) — Open-source tool that gives coding agents roles and inboxes for multi-agent collaboration, cited as a real always-on agent system · area: ai-llm
- [CodeRabbit](https://www.coderabbit.ai) — AI code review platform (sponsor); CodeRabbit Secure adds Multi-Repo Analysis, Deep Scans, PR security checks, an Attack Surface Map, Security Blast Radius and Fix with AI · area: security
- [next](https://www.npmjs.com/package/next) — Next.js React framework; CVE-2025-29927 let a client-sent x-middleware-subrequest header skip middleware auth, fixed in 15.2.3 · area: web-frameworks
- [FastAPI](https://fastapi.tiangolo.com) — Python web framework used for both demo services · area: web-frameworks
- [SQLite](https://www.sqlite.org) — Embedded database behind the demo orders service · area: databases-orms
- [Claude Code](https://github.com/anthropics/claude-code) — Anthropic's terminal coding agent, used to generate the test code in the experiment · area: ai-llm

## Worth learning next

- Authorization patterns in Node.js microservices (policy checks per resource, not per route).
- OWASP API Security Top 10, especially BOLA/IDOR.
- Durable inbox/outbox patterns for event-driven workers (ties to Kafka consumers).

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/security-breaks-in-the-gaps-between
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a1e69b5dc624682)
