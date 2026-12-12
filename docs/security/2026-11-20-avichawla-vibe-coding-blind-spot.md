---
title: "Vibe Coding Has a Blind Spot"
source: "Daily Dose of Data Science"
date: 2026-11-20
topic: security
tags: [access-control, coding-agents, authorization, internal-tools]
link: "https://blog.dailydoseofds.com/p/vibe-coding-has-a-blind-spot"
gmail_thread: "1a1f6692ad640e3d"
---

## Summary

A partner piece arguing that AI-built apps fail on access control because each app writes its own check in its own way, so nobody can see or audit them together. It shows three coding agents building the same salary table and then enforces row-level access once at the data connection, so every app querying the table gets the same policy without code changes.

## Key takeaways

- Real incidents of AI-built apps leaking data came from missing access layers, not from bad code: nothing sat between the app and the database deciding who reads what.
- Coding agents optimize for "the app works" and put authorization inside each app (a WHERE clause here, a UI filter there), which multiplies as teams ship more internal tools.
- Per-app checks are a liability: requirement changes need edits everywhere, audits need reading every codebase, and one forgotten check exposes every row.
- Enforce access centrally on the data layer: deny by default, per-group policies, row filters (e.g. a manager sees only their team), identity from the platform's login, and one audit log of narrowed or blocked queries.
- Keep database credentials out of agent-generated code by routing queries through a managed resource.

## Links

- [Vibe Coding Has a Blind Spot](https://blog.dailydoseofds.com/p/vibe-coding-has-a-blind-spot) — The issue itself; every outbound link goes to its partners (Deepnote, Retool), so there are no separate references. It cites the Moltbook database exposure found by Wiz and Red Access's report of about 5,000 exposed vibe-coded apps, then shows one Retool data-access policy narrowing rows for three agent-built apps.

## Packages and tools

- [Retool](https://retool.com) — Platform for internal apps; its Data Access Enforcement applies deny-by-default, per-group row-filter policies on a PostgreSQL resource for every query (partner) · area: security
- [@tryretool/cli](https://www.npmjs.com/package/@tryretool/cli) — Retool CLI used to init, check and push agent-built apps (`retool init`, `retool check`, `retool push --wait`) · area: cli-terminal
- [Deepnote](https://deepnote.com) — Data notebook platform whose rebuilt data apps let Claude Code, Codex, Claude and ChatGPT edit one live app backed by SQL and Python cells (sponsored opener) · area: utilities
- [Claude Code](https://github.com/anthropics/claude-code) — Anthropic's terminal coding agent, used to generate the test code in the experiment · area: ai-llm
- [Codex](https://github.com/openai/codex) — OpenAI's coding agent CLI, one of the agents used alongside Claude Code · area: ai-llm
- [Cursor](https://cursor.com) — AI code editor, the third agent that built the same salary table · area: ai-llm
- [pnpm](https://www.npmjs.com/package/pnpm) — Node.js package manager used to install the Retool CLI globally · area: build-tooling
- [PostgreSQL](https://www.postgresql.org) — Relational database used as the shared data store in the demo · area: databases-orms

## Worth learning next

- Postgres row-level security (RLS) policies as a database-native version of this pattern.
- Centralized authorization services (policy engines such as OPA or Cedar) for Node.js backends.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/vibe-coding-has-a-blind-spot
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a1f6692ad640e3d)
