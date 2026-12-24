---
title: "How to build a Team OS in Claude Code with Hannah Stulberg, PM @ DoorDash"
source: "Product Growth (Aakash Gupta)"
date: 2026-04-08
topic: llm-usage
tags: [claude-code, claude-md, context-engineering, knowledge-management, plan-mode, ai-pm]
link: "https://www.news.aakashg.com/p/claude-code-team-os"
gmail_thread: "19d69c5df37458b1"
---

## Summary

A podcast episode plus written guide on running a product team from one shared GitHub repo that every function checks work into and any coding agent can navigate: a "Team OS". It covers the repo layout (root and nested CLAUDE.md files as navigation maps), a three-tier model for spending context, putting metrics, SQL and schemas in the repo so anyone can self-serve analytics, planning-first doc writing with plan mode and parallel agents, and a daily learning loop.

## Key takeaways

- Keep the root CLAUDE.md under a page (doc index, team roster with handles, channel map, under about 500 tokens); give every major folder its own CLAUDE.md that is only a map. In the episode a customer question used about 3% of the context window because the agent went straight to the right files.
- Three context tiers: always loaded (root file), loaded when the agent enters a folder (200-500-token indexes), loaded on demand (PRDs, transcripts, queries). Split analytics into `metrics.md`, `queries/` and `schemas/` so "what does this metric mean" reads one small file.
- Store call summaries in one shared format (a skill) instead of full transcripts: a one-hour call is 10,000+ tokens, a summary about 500, and uniform summaries make cross-customer analysis easy.
- Make "repo updated" a launch gate: metric definitions, analyst-verified SQL, schemas, dashboard links and investigation playbooks; the analyst must own and audit playbooks or the agent will be confidently wrong.
- For long docs, plan first (plan mode, have the agent question you), split writing across agents that each write to a temp file so the parent's context doesn't overflow, and save plan files to the repo because native ones expire in 1-3 days. Skills auto-invoke only about 70% of the time, so name them in the plan.
- Failure modes: flat repo with no indexes (agents explore and burn tokens), an overstuffed root file, not clearing context between tasks, and letting repo content go stale.

## Links

- The email links (Hannah Stulberg's In The Weeds newsletter and example GitHub repo, the author's guides on a PM operating system, context engineering, Claude Code setup, product launches, PRDs and an AI PM learning roadmap, and related podcast episodes) were tracking redirects only and could not be resolved. (not read: fetch limit)

## Packages and tools

- [Claude Code](https://github.com/anthropics/claude-code) — Anthropic's terminal coding agent used as the Team OS interface (plan mode, skills, subagents) · area: ai-llm
- [Playwright MCP](https://github.com/microsoft/playwright-mcp) — MCP server for browser automation, suggested for verifying front-end output · area: testing

## Worth learning next

- Apply the nested CLAUDE.md / three-tier pattern to a backend monorepo (services, runbooks, schemas).
- Orchestrating parallel subagents that write to files rather than returning large results.

## Source

- Issue on the web: https://www.news.aakashg.com/p/claude-code-team-os
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19d69c5df37458b1)
