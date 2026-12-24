---
title: "How PMs Ship 100K Lines of Code at OpenAI with Ryan Lopopolo, Member of Technical Staff"
source: "Product Growth (Aakash Gupta)"
date: 2026-05-26
topic: llm-usage
tags: [harness-engineering, codex, agents-md, ai-pm, coding-agents]
link: "https://www.news.aakashg.com/p/ryan-lapopolo-podcast"
gmail_thread: "19e6165417f6c64c"
---

## Summary

Aakash Gupta interviews Ryan Lopopolo, the OpenAI engineer behind the company's "harness engineering" write-up, whose frontier team has PMs, designers and engineers all shipping through the same agent harness; PMs alone shipped about 100K lines of production code without opening an IDE. The post explains the harness (agents.md plus an in-repo docs tree, tests and lints that encode taste, persona-based review agents, observability and computer use), the case study of building an internal agent app from an empty repo with no human-typed production code, and the new job descriptions for each role.

## Key takeaways

- The harness is the repo environment that teaches the agent how the team builds: an always-loaded `agents.md` describing the loop (read docs, plan, implement, test, request review) and pointing at a docs tree of patterns, journeys, design rules and past decisions; execution plans are written back as history.
- Encode taste and non-functional rules as failing tests and lints (module boundaries, docs that must change together, even curly quotes in UI strings), because the model treats every failure message as an instruction; "the suite is the style guide".
- A matrixed CI job runs specialised review agents with persona docs (frontend architect, reliability engineer, appsec engineer); their findings fix the change and then become new docs or tests so the mistake class doesn't recur.
- Agents must prove a feature works through user paths: they spin up a local metrics/logs stack and use computer use to click through the app.
- Case study: from an empty repo with engineers only allowed to touch the harness, the app reached about 1M lines of code plus about 250K lines of in-repo markdown prompts; every failure was answered by asking what the harness was missing.
- Role shifts: PMs write markdown PRDs plus tests and evals the agent can run (a skills-library feature went from one weekly review to shipped within the week); designers own "painted door" UI with no-op backends and instrumentation; engineers become harness engineers managing "a cluster of interns named Codex".

## Links

- [Harness engineering (OpenAI)](https://openai.com/index/harness-engineering/) — Ryan Lopopolo's OpenAI post on building software where agents write the code and humans build the environment around them. (not read: fetch limit)

## Packages and tools

- [Codex](https://openai.com/codex/) — OpenAI's coding agent, run against repos with an agents.md harness. · area: ai-llm
- [Electron](https://www.npmjs.com/package/electron) — Desktop app framework the case-study internal agent app was built on. · area: frontend-ui

## Worth learning next

- Add an `AGENTS.md` (or CLAUDE.md) plus a `docs/` tree to one of your Node.js repos, and turn one recurring review comment into a lint or test.
- Try a CI job that runs two or three persona review agents (security, reliability) on each PR and feeds findings back as rules.

## Source

- Issue on the web: https://www.news.aakashg.com/p/ryan-lapopolo-podcast
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19e6165417f6c64c)
