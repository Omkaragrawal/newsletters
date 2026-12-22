---
title: "The Pulse: tech companies move to open AI models"
source: "The Pragmatic Engineer"
date: 2026-09-10
topic: llm-usage
tags: [ai-spend, open-models, llm-routing, agent-costs, prompt-caching]
link: "https://newsletter.pragmaticengineer.com/p/the-pulse-tech-companies-move-to-888"
gmail_thread: "1a08c617b14f4ec2"
---

## Summary

A free bonus issue republishing one topic from a recent The Pulse: how companies cut AI bills after overspending earlier in the year. Uber held AI costs flat despite rising usage, Pinterest runs post-trained open models at under 8% of the cost of closed ones, AT&T cut some costs 56% with a 2% quality drop, and a Databricks survey of Stripe, Coinbase, Uber and Ramp ranks open models and smart routing as the biggest levers.

## Key takeaways

- The biggest savings come from moving suitable workloads to open-weight models on inference providers (2 to 20x cheaper), then from routing simple requests to cheaper models; spending caps and context optimization help far less.
- Uber's playbook cut cost per request 34% and per session 52%: weekly benchmarks on real work, cheaper models for subagents, defaulting to Medium effort (best cost-to-output ratio), auto-compaction above 400K tokens even on 1M-context models, and prompt caching in its in-house harness.
- Keep frontier models for hard tasks like code generation and use open models for lighter ones like summarizing past code changes (AT&T's split, via a LiteLLM router).
- Post-training open models on your own data can beat closed models for narrow product use cases (Pinterest's claim).
- Price gaps are now large enough to drive switching: the newsletter cites the top Anthropic model as about 100x the price of the cheapest capable alternatives.
- Other items in that week's Pulse: AI agents' heavy tool use is causing CPU shortages (secure compute early), and a question of whether engineers lose incident skills when AI handles the simple incidents, with aviation-style regular drills as a possible answer.

## Links

- [The Pulse: tech companies move to open AI models](https://newsletter.pragmaticengineer.com/p/the-pulse-tech-companies-move-to-888) — The issue itself; its sources (Uber's engineering blog post on token-cost optimizations, The Information on AT&T, the Databricks survey, Ramp's spend data) are only linked through tracking redirects (not read: from issue text).

## Packages and tools

- [LiteLLM](https://github.com/BerriAI/litellm) — Open-source LLM gateway and router AT&T used to send lighter tasks to open models · area: ai-llm
- [Claude Code](https://github.com/anthropics/claude-code) — Coding agent whose spend Uber struggled to justify before optimizing · area: ai-llm

## Worth learning next

- Set up a LiteLLM gateway with per-task model routing and a weekly benchmark on your own tasks.
- Context compaction and prompt caching strategies for long agent sessions.

## Source

- Issue on the web: https://newsletter.pragmaticengineer.com/p/the-pulse-tech-companies-move-to-888
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a08c617b14f4ec2)
