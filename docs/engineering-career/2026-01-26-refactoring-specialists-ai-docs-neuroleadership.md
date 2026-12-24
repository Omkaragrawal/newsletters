---
title: "Specialists, AI docs, and neuroleadership"
source: "Refactoring"
date: 2026-01-26
topic: engineering-career
tags: [team-structure, platform-engineering, documentation, adr, engineering-management, leadership]
link: "https://refactoring.fm/p/specialists-ai-docs-and-neuroleadership"
gmail_thread: "19bf9b40a04d4b17"
---

## Summary

Luca Rossi's Monday Ideas edition #192 has three short ideas. First, strong teams put generalists on product work and specialists on platform work, where platform engineering is product engineering for internal customers. Second, a cheat sheet for how documentation changes when AI is a main reader. Third, the SCARF model from a podcast with neuroleadership coach Meg Adams: five social domains the brain treats as threat or reward. A survey promo at the top is left out.

## Key takeaways

- Generalists scale throughput, specialists scale quality: use a senior specialist (for example a frontend expert) to build the shared component system or platform others build on, not another feature form.
- Docs for AI readers: write down business context once (a "master prompt" one-pager about the company, team and goals), record decisions rather than descriptions, keep docs in Markdown in the repo next to the code, let AI own the "how" layer (comments, API docs, runbooks) updated on every commit, and connect AI to Slack, Linear, repos and wikis.
- ADRs work like an append-only log: never edit an old decision, write a new one that supersedes it, so both people and AI can trace the current state and the reasoning behind it.
- SCARF: Status, Certainty, Autonomy, Relatedness and Fairness are judged constantly in social situations; when threatened, the brain diverts resources from planning and reasoning. For engineers, certainty (moving goalposts) and autonomy (control over time and approach) are the ones most often hit.

## Links

- [Refactoring podcast](https://refactoring.fm/podcast) — The newsletter's podcast page, linked from the masthead. (not read: fetch limit)
- [The state of AI adoption in engineering](https://refactoring.fm/p/the-state-of-ai-adoption-in-engineering) — An earlier Refactoring survey report on how teams adopt AI tools. (not read: fetch limit)
- [The path to engineering maturity](https://refactoring.fm/p/the-path-to-engineering-maturity) — Report from a survey of about 350 engineers and managers, covering what successful teams do, their practices and metrics, and a "Pyramid of Engineering Maturity" framework.
- [What does an elite team look like today?](https://refactoring.fm/p/what-does-an-elite-team-look-like) — The author's longer take on modern team shape, including the product-generalist and platform-specialist split. (not read: fetch limit)
- [Master Prompt method](https://www.youtube.com/watch?v=_K_F_icxtrI) — Hayden Miyamoto's video on keeping one long document that gives AI full context about your business. (not read: failed)
- [Architecture Decision Records](https://adr.github.io/) — Community site with ADR templates, tools and guidance for recording architecture decisions. (not read: fetch limit)
- [How AI is changing engineering docs](https://refactoring.fm/p/how-engineering-docs-change-with) — Asks what docs are for once AI can read code and draft docs; notes developers skip unreliable docs and ask senior colleagues instead, which drains their time, and discusses AI as a fix with Unblocked's founder.
- [Building psychologically safe teams](https://refactoring.fm/p/building-psychologically-safe-teams) — The podcast interview with Meg Adams on neuroleadership and the SCARF model. (not read: fetch limit)
- [Interview with Meg Adams (video)](https://www.youtube.com/watch?v=_vgx8TAlgbk) — Video version of the same interview. (not read: failed)

## Worth learning next

- Start an ADR folder in a service repo and write the next design choice (for example a queue or retry policy) as a superseding record.
- Write a one-page business-context file (an AGENTS.md or CLAUDE.md) for a codebase and see whether agent output improves.

## Source

- Issue on the web: https://refactoring.fm/p/specialists-ai-docs-and-neuroleadership
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19bf9b40a04d4b17)
