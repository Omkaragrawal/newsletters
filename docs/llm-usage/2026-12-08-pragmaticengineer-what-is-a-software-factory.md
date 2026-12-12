---
title: "What's a 'software factory' anyway?"
source: "The Pragmatic Engineer"
date: 2026-12-08
topic: llm-usage
tags: [software-factory, coding-agents, ci-cd, engineering-practices]
link: "https://newsletter.pragmaticengineer.com/p/what-is-a-software-factory"
gmail_thread: "1a2569d950e2fbce"
---

## Summary

Traces the "software factory" idea from Bob Bemer's 1968 paper through Hitachi's and SDC's 1970s factories to today's agentic pipelines at OpenAI, Ramp, Stripe, Uber and others. Historically, factories succeeded when they standardised practices and training, and failed when unfamiliar requirements arrived. The 2026 versions are mostly much better developer tooling: cloud coding harnesses, AI code review, agentic deploys and monitoring. The article questions whether "factory" is the right frame at all versus plain engineering rigor.

## Key takeaways

- Hitachi cut late projects from 74% (1970) to 7% (1974) mainly through standard practices and training, not automation.
- SDC's factory worked for nine of ten projects, then broke on an unfamiliar domain (LAPD) where requirements analysis took two years.
- The Ralph loop (run the agent repeatedly with a fresh context, one plan item per iteration) became a built-in feature of harnesses, so "loop engineering" faded fast.
- Modern "factories" combine cloud coding harnesses, AI code review, automated rollouts, agentic log monitoring and AI on-call helpers.
- Prefer small "dark loops" (e.g. reviewer agent feeds fixes back to builder agent) over a fully autonomous "dark factory"; slop in, slop out still applies.
- More AI-written code shifts the bottleneck to review and verification, reviving interest in static analysis and formal methods.

## Links

- [Bob Bemer's software factory proposal (archived)](https://web.archive.org/web/20010406041743/http://www.bobbemer.com/FACTORY.HTM) — An archived copy of Bemer's own page about the 1968 idea, where he suggested General Electric build a "software factory" with standard tools and measured output. (not read: failed)
- [Factory Concepts and Practices in Software Development](https://dspace.mit.edu/entities/publication/4a1f31a9-e744-4dbe-b251-dbc86fcb0ce6) — Michael Cusumano's 1989 MIT Sloan working paper giving a historical overview of software factories, including the SDC and Japanese efforts the article draws on; the record links to the full PDF.
- [Defense Science Board report on software acquisition (2018)](https://www.cto.mil/wp-content/uploads/2023/07/DSB-SWA-Report-2018.pdf) — A US Defense Science Board task force report on adopting continuous commercial development practices; it recommends judging contractors on how good their software factory (automated build, test and delivery environment) is and requiring a demonstration of it.
- [Ralph Wiggum as a "software engineer"](https://ghuntley.com/ralph/) — Geoffrey Huntley's post introducing the Ralph technique: a coding agent run in a bash loop that completes one task per pass, steered by specs, a plan file and test feedback, which he used to build an experimental programming language.
- [Peter Steinberger's post on loop engineering](https://x.com/steipete/status/2063697162748260627) — A post on X by the creator of OpenClaw that helped spread the loop-engineering approach. (summary from the article)
- [Welcome to Gas Town](https://steve-yegge.medium.com/welcome-to-gas-town-4f25ee16dd04) — Steve Yegge introduces Gas Town, his system for running many Claude Code agents at once on top of a Git-backed issue tracker, explains its worker roles and workflow ideas, and warns that it is new, costly and only for experienced users.
- [Minions: Stripe's one-shot, end-to-end coding agents](https://stripe.dev/blog/minions-stripes-one-shot-end-to-end-coding-agents) — Stripe describes its unattended in-house coding agents, which write all the code for more than a thousand merged pull requests a week while humans review it.
- [Building Agent Chip](https://monzo.com/blog/building-agent-chip) — Monzo explains its in-house agent that helps with incidents, small product fixes and routine code across Slack, Linear and GitHub, running in sandboxed containers behind a proxy; agents now write about 10% of merged PRs and run over 1,800 tasks a day.
- [Why software factories fail](https://x.com/dexhorthy/article/2080697380379427275) — Dex Horthy's article on X sketching an agentic software factory and why fully autonomous "dark factory" attempts tend to fail. (summary from the article)

## Packages and tools

- [Ralph loop](https://ghuntley.com/ralph/) — Technique of rerunning a coding agent in a loop with fresh context and one plan item per pass; now built into many harnesses. · area: ai-llm
- [Gas Town](https://github.com/steveyegge/gastown) — Steve Yegge's multi-agent orchestration environment for coding agents. · area: ai-llm
- [OpenClaw](https://github.com/openclaw/openclaw) — Open-source personal AI agent whose creator popularised loop engineering. · area: ai-llm
- [Stripe Minions](https://stripe.dev/blog/minions-stripes-one-shot-end-to-end-coding-agents) — Stripe's in-house one-shot coding agents. · area: ai-llm
- [Monzo Agent Chip](https://monzo.com/blog/building-agent-chip) — Monzo's in-house agent for incidents and routine code changes. · area: ai-llm

## Worth learning next

- Building an agent-assisted review/fix loop in CI for a Node.js repo (lint, tests, AI reviewer, human gate).
- Context engineering for long-running coding agents.

## Source

- Issue on the web: https://newsletter.pragmaticengineer.com/p/what-is-a-software-factory
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a2569d950e2fbce)
