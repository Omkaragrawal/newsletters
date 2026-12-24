---
title: "How DoorDash Launches a New Country in One Week"
source: "ByteByteGo"
date: 2026-04-21
topic: system-design
tags: [case-study, workflow-orchestration, modular-architecture, state-management, migration]
link: "https://blog.bytebytego.com/p/how-doordash-launches-a-new-country"
gmail_thread: "19db0ad6881f4efa"
---

## Summary

A case study of DoorDash's rebuild of Dasher (courier) onboarding. The legacy system had three coexisting API versions, hard-coded step sequences, deep country-specific if/else chains, inconsistent vendor integration and progress spread across many tables, so each new country took months. The new design splits onboarding into a thin orchestrator, per-market workflow definitions and self-contained step modules behind one interface, with a single JSON "status map" holding each applicant's progress. After the US moved first in January 2025, Australia took under a month, Canada two weeks, Puerto Rico a week and New Zealand almost no new code.

## Key takeaways

- Three layers with one job each: an orchestrator that only picks the workflow from context (country, market type), workflow definitions that are just ordered lists of step references, and step modules that collect, validate, call vendors, retry and report, without knowing which workflow they're in or what comes next.
- A shared step contract (process, isStepCompleted, return response data) is what makes steps reusable: the address step built once was dropped into Australia before compliance, then reused by Canada and trialled in US regions with no new code.
- Composite steps (e.g. PersonalDetails wrapping profile, extra info and vehicle) absorb per-market screen differences, and steps can be conditional (a waitlist step only where supply needs it) or appear more than once.
- One status map per applicant: each step writes only its own JSON entry via atomic key merges, the workflow layer only reads it, and each step decides its own completion rule (e.g. whether SKIPPED counts as done); one query shows where anyone stands.
- Migrate by running old (V2/V3) and new systems side by side with throwaway sync of in-flight progress; every country rollout shipped with zero regressions or drop-off changes.
- Trade-offs: modularity adds coordination overhead and is overkill for a single market; compliance generalises across countries far less than addresses; DoorDash kept workflows code-defined rather than config-driven because config is harder to debug and test.
- The steps are modules inside one service, not microservices, so the pattern is about logical decomposition and interfaces and works inside a monolith too; it fits checkout flows, approval pipelines and moderation queues.

## Links

- [DoorDash's composable Dasher onboarding platform (InfoQ)](https://www.infoq.com/news/2026/03/doordash-dasherglobal-onboarding) — News coverage of the same DoorDash engineering post ("Unified Dasher Onboarding: A Modular Platform to Scale Globally"), which the email cites only through a tracking redirect. (not read: fetch limit)

## Worth learning next

- Model one multi-step flow in your Node.js backend (KYC, loan application, checkout) as a step interface plus per-variant workflow lists, with a JSONB status map in Postgres updated by `jsonb_set`/key merge.
- Compare code-defined workflows with a workflow engine (Temporal, AWS Step Functions) for retries, versioning and visibility.

## Source

- Issue on the web: https://blog.bytebytego.com/p/how-doordash-launches-a-new-country
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19db0ad6881f4efa)
