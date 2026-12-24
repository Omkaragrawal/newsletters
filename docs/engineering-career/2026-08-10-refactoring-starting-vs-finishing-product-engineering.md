---
title: "Starting vs finishing, product engineering, and weekly readings! 💡"
source: "Refactoring"
date: 2026-08-10
topic: engineering-career
tags: [ai-productivity, product-engineering, flow-metrics, ai-assisted-development, weekly-digest]
link: "https://refactoring.fm/p/starting-vs-finishing-product-engineering"
gmail_thread: "19fea7fb5e5260de"
---

## Summary

A Monday Ideas edition with two short essays and three readings. AI makes it easy to start work but not to finish it, so teams pile up unfinished branches and PRs; and once coding is fast, coordination becomes the ceiling, which product engineering (one engineer owning more of the product loop) tries to lift. The readings cover the developer as an orchestra conductor of agents, why LLMs reward expertise, and why you should not just forward AI output to colleagues.

## Key takeaways

- Little's law applies to AI-era teams: lead time = work in progress / throughput, so if AI raises WIP but throughput is flat, you only lengthen the queue; the Faros data showed more stalled work, more restarts and sometimes fewer deployments.
- Measure how much valuable work reaches users, not how much work is started.
- Engineers spend a small slice of the week coding; the rest is meetings, waiting, handoffs and status, so the next gain is letting one engineer own more context and make more local decisions with fewer handoffs.
- Product engineering needs shared infrastructure: product context, a design platform and tight feedback loops so broader ownership is safe.
- When you use AI in a team, read, check, compress and add context before passing output on; otherwise you are a "meat proxy" and people may as well ask the model.
- AI rewards domain expertise: experts ask better questions, steer harder and spot weak answers faster.

## Links

- [Acceleration whiplash (Refactoring)](https://refactoring.fm/p/acceleration-whiplash) — Luca's earlier piece on the Faros findings that AI speeds coding but leaves more stalled, unfinished work. (not read: fetch limit)
- [AI Engineering Report 2026: The Acceleration Whiplash (Faros AI)](https://www.faros.ai/research/ai-acceleration-whiplash) — The underlying research report on AI's effect on delivery metrics. (not read: fetch limit)
- [The Conductor Developer (Rachel Laycock)](https://martinfowler.com/rachels-ramblings/conductor-developer.html) — Thoughtworks' CTO on developers becoming conductors who keep the whole system in mind while many specialised agents do the parts. (not read: fetch limit)
- [LLMs reward expertise (Sean Goedecke)](https://seangoedecke.com/llms-reward-expertise) — Argues the better you know a domain, the more you get out of an LLM, because you can steer it and catch its mistakes. (not read: fetch limit)
- [Don't be a meat proxy (Niklas Gruhn, via Simon Willison)](https://simonwillison.net/2026/Aug/3/dont-be-a-meat-proxy/) — A short note that relaying raw AI output to teammates adds no value; your job is to verify and condense it. (not read: fetch limit)

## Packages and tools

- [42: The AI Builder's Stack companion setup](https://refactoring.fm/p/starting-vs-finishing-product-engineering) — Sponsor's MIT-licensed Claude Code setup with 42 subagents, rule packs and a commit guard blocking force-pushes and staged secrets (sponsor mention; repo not linked cleanly) · area: ai-llm

## Worth learning next

- Track WIP limits and lead time on your own team board, before and after adopting coding agents.
- What a product engineer owns end to end, and which product context a backend lead needs to make local decisions.

## Source

- Issue on the web: https://refactoring.fm/p/starting-vs-finishing-product-engineering
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19fea7fb5e5260de)
