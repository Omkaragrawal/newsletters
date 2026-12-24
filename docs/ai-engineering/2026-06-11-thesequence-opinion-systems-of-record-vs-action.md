---
title: "The Sequence Opinion: Systems of Record vs. Systems of Action"
source: "TheSequence"
date: 2026-06-11
topic: ai-engineering
tags: [ai-agents, saas, enterprise-ai, agent-architecture]
link: "https://thesequence.substack.com/p/the-sequence-opinion-systems-of-record"
gmail_thread: "19eb6677396e476a"
---

## Summary

An opinion essay arguing that agentic AI doesn't kill SaaS but changes what enterprise software is for. For twenty years the hidden constant was that a human is the actor: people log in, read dashboards, fill forms and approve things, and the software is a database wrapped in forms, permissions, workflows and audit logs. As agents become the actors, the thesis says, value moves from the system that holds canonical state (the system of record) to the system that can act on that state safely, reliably and observably (the system of action). The free email has only the opening; the full argument is for paid subscribers.

## Key takeaways

- Systems of record won by holding durable, shared business state: tables, roles, reports and audit logs. That layer stays useful but stops being where the value is.
- The new winning layer is the one that lets agents take actions against that state with safety (permissions, guardrails), reliability (retries, idempotency) and observability (traces, audit).
- For backend engineers this points at action APIs, not CRUD forms: well-scoped tools, transactional side effects and audit trails that agents can call.

## Worth learning next

- Designing agent-facing APIs: scoped permissions, idempotent actions and an audit log for every tool call.
- How MCP servers expose actions over existing SaaS data, and what they need for safe writes.

## Source

- Issue on the web: https://thesequence.substack.com/p/the-sequence-opinion-systems-of-record
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19eb6677396e476a)
