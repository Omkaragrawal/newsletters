---
title: "How to Ship Your First Pull Request as a PM"
source: "Product Growth (Aakash Gupta)"
date: 2026-04-15
topic: engineering-career
tags: [ai-pm, product-management, claude-code, claude-md, pull-requests]
link: "https://www.news.aakashg.com/p/pm-guide-ship-production"
gmail_thread: "19d8e6ab30914aac"
---

## Summary

Aakash Gupta argues that PMs, CPOs and even CEOs are now shipping production code with coding agents, citing Rippling's CPO, Garry Tan's open-sourced gstack setup, Boris Cherny's all-AI PRs and OpenAI's Codex team. The free part redraws the PM, design and engineering boundaries and introduces "planning in Git": specs as `PLANNING.md` files in the code repo, with a PM-focused `CLAUDE.md`. The paid part (PR skill file, copy tests, production monitoring and a teardown) is cut off.

## Key takeaways

- The roles did not merge, the boundaries moved: PMs take copy, config, AI prompts, planning docs and small front-end changes; designers ship coded prototypes and design-system changes; engineering concentrates on architecture, infrastructure, security, complex logic, performance and code review.
- Anthropic's head of product said code output per engineer grew about 200%, shifting the bottleneck from writing code to reviewing it; PMs shipping small changes is one way to relieve that load.
- Put specs where the builder works: a short `PLANNING.md` in the repo with problem, hypothesis, a primary metric, guardrail metrics (e.g. high-priority CTR may not drop more than 2%, DAU not more than 1%) and a rollout with a kill rule (10% of users for two weeks, stop if mute rate improves less than 5%) can replace a long doc and a review meeting, and `git log` explains why things shipped.
- A `CLAUDE.md` in the project root encodes product context, coding standards for PM-scoped changes, review expectations and what the PM must not touch, so the agent applies that judgment every session.
- When PMs build their own ideas, their specs get sharper because they learn what an agent needs to execute well.

## Links

- [gstack](https://github.com/garrytan/gstack) — Garry Tan's open-sourced Claude Code setup, said to pass 65K GitHub stars. (not read: fetch limit)
- Rippling CPO Matt MacInnis's post on the three shifts (planning in markdown in Git and more), Boris Cherny on uninstalling his IDE, Jiaona Zhang on PMs going to production, OpenAI's account of 1,500 merged PRs with no hand-written code, Superhuman's use of Codex for PM changes, the Zenflow CTO's post about a PM shipping a feature in a day, and Cat Wu's TechCrunch interview are all cited only through tracking links in the email. (not read: failed)

## Packages and tools

- [gstack](https://github.com/garrytan/gstack) — Garry Tan's Claude Code configuration and skills. · area: ai-llm
- [Claude Code](https://github.com/anthropics/claude-code) — Coding agent used for the PM workflow, configured through `CLAUDE.md`. · area: ai-llm
- [Codex](https://github.com/openai/codex) — OpenAI's coding agent used by Superhuman PMs for small changes. · area: ai-llm
- [v0](https://v0.app/) — Vercel's AI UI generator that designers use for coded prototypes. · area: frontend-ui
- [Cursor](https://cursor.com/) — AI code editor used for coded prototypes. · area: ai-llm

## Worth learning next

- As a backend lead, define a "PM zone" in your repo (copy, config, prompt files) with CODEOWNERS and CI checks so non-engineers can ship safely.
- Try writing a feature plan as a `PLANNING.md` with guardrail metrics and a kill rule before the next sprint.

## Source

- Issue on the web: https://www.news.aakashg.com/p/pm-guide-ship-production
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19d8e6ab30914aac)
