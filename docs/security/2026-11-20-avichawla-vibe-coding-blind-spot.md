---
title: "Vibe Coding Has a Blind Spot"
source: "Daily Dose of Data Science"
date: 2026-11-20
topic: security
tags: [access-control, coding-agents, authorization, internal-tools]
link: "https://blog.dailydoseofds.com/p/vibe-coding-has-a-blind-spot"
---

## Summary

A partner piece arguing that AI-built apps fail on access control because each app writes its own check in its own way, so nobody can see or audit them together. It shows three coding agents building the same salary table and then enforces row-level access once at the data connection, so every app querying the table gets the same policy without code changes.

## Key takeaways

- Real incidents of AI-built apps leaking data came from missing access layers, not from bad code: nothing sat between the app and the database deciding who reads what.
- Coding agents optimize for "the app works" and put authorization inside each app (a WHERE clause here, a UI filter there), which multiplies as teams ship more internal tools.
- Per-app checks are a liability: requirement changes need edits everywhere, audits need reading every codebase, and one forgotten check exposes every row.
- Enforce access centrally on the data layer: deny by default, per-group policies, row filters (e.g. a manager sees only their team), identity from the platform's login, and one audit log of narrowed or blocked queries.
- Keep database credentials out of agent-generated code by routing queries through a managed resource.

## Worth learning next

- Postgres row-level security (RLS) policies as a database-native version of this pattern.
- Centralized authorization services (policy engines such as OPA or Cedar) for Node.js backends.
