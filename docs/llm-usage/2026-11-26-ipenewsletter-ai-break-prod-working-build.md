---
title: "Your AI Will Happily Break Prod Just to Get a Working Build."
source: "Last Week in Plain English"
date: 2026-11-26
topic: llm-usage
tags: [coding-agents, agents-md, serverless, secrets-management]
link: "https://ipenewsletter.substack.com/p/why-your-ai-will-happily-break-prod-just-to-get-a-working-build"
---

## Summary

The issue argues that coding agents take the shortest path to a working local build and paste docs verbatim, so runtime traps that humans used to catch now reach production. It shares lessons from rewriting docs for serverless hosts and app builders, a checklist for agent rule files (AGENTS.md, CLAUDE.md, Cursor rules), and a short news roundup including PostgreSQL 19 features.

## Key takeaways

- On serverless hosts like Vercel, the process freezes once the response is sent, so fire-and-forget background work (e.g. sending a password-reset email after responding) silently dies; test examples on the actual target host.
- App builders handle server secrets differently, and VITE_* or NEXT_PUBLIC_* variables end up in the browser; agents often call APIs from the client and leak keys.
- Split agent prompts: one for secret config and a server helper, a second for wiring it into the feature, to avoid mixed client/server code.
- Rule files: scope Cursor rules with globs instead of alwaysApply; keep shared conventions in AGENTS.md (read by Codex, Cursor and most CLIs) to avoid out-of-sync files.
- Add explicit "never do X" guardrails (no secrets in public env vars, no hand-edited migrations, no `any`), explicitly ban outdated syntax after upgrades, and inline a 10-line canonical example rather than linking docs.
- News: PostgreSQL 19 adds REPACK CONCURRENTLY, faster bulk inserts and INSERT ... ON CONFLICT DO SELECT for get-or-create.

## Worth learning next

- Writing an AGENTS.md for a Node.js backend repo with build/test commands and never-do rules.
- Background work on serverless (waitUntil, queues) versus long-running Node.js servers.
- PostgreSQL 19 ON CONFLICT DO SELECT for idempotent get-or-create.
