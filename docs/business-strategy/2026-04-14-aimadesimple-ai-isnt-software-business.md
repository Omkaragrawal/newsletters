---
title: "AI Isn't a Software Business Anymore"
source: "Artificial Intelligence Made Simple"
date: 2026-04-14
topic: business-strategy
tags: [ai-economics, ai-pricing, data-centers, energy, ai-infrastructure]
link: "https://www.artificialintelligencemadesimple.com/p/ai-isnt-a-software-business-anymore"
gmail_thread: "19d8b398eabc9949"
---

## Summary

Devansh's March 2026 AI market report argues that AI has stopped behaving like a software industry. Google is waging a utility-style price war (Gemini 3.1 Flash-Lite at $0.25 per million input tokens and Gemini Flash Live voice priced per minute), OpenAI, Microsoft and NVIDIA are each repositioning around that, and the real constraint on deployment has become electrical power rather than compute. He describes how Western players are financing the build-out with debt and cross-investment, compares US and Chinese grid capacity, and concludes that the AI stack has split into four layers with very different economics that SaaS metrics misread.

## Key takeaways

- Gemini Flash Live costs $0.005 per input minute and $0.018 per output minute, so a 24/7 voice agent runs about $25 a day (about $9,460 a year); per-minute pricing also makes voice AI easy for non-technical firms to budget.
- OpenAI's purchase of Astral (maker of uv and Ruff) is read as a bet that coding agents fail on dependencies and environments more than reasoning, so owning the best Python sandbox matters.
- NVIDIA's Vera CPU targets agent orchestration (22,500 concurrent environments per liquid-cooled rack) and its rack-level blueprints make it an industrial architect, not just a chip vendor.
- Power is the bottleneck: the US grid is about 1.37 TW against China's about 3.89 TW (adding 500 GW last year); data centers designed as "dispatchable" loads that can cut demand by a third in under a minute win permits faster.
- The build-out runs on leverage (OpenAI's $122B round, NVIDIA's $2B into Nebius, hyperscaler debt); if enterprise ROI on agents takes 24 rather than 12 months, today's cheap API prices could rise sharply.
- The stack now has four layers: commodity inference utility, hardware infrastructure financed like industrial projects, workflow/distribution with SaaS margins, and compliance/orchestration "tollbooths".

## Links

- Deep dive on Weka and why stateful agents strain storage — Earlier AI Made Simple piece referenced for the cost of keeping agent state (not read: failed; tracking link only).
- The low-tech revolution — Earlier AI Made Simple piece on AI spreading into low-tech industries, the author's bet for what comes next (not read: failed; tracking link only).

## Packages and tools

- [uv](https://github.com/astral-sh/uv) — Fast Python package and project manager from Astral, now owned by OpenAI · area: build-tooling
- [Ruff](https://github.com/astral-sh/ruff) — Fast Python linter and formatter from Astral · area: build-tooling

## Worth exploring next

- How inference pricing (per token vs per minute) changes the unit economics of a voice or agent product.
- Data-center power, interconnection queues and demand response as constraints on cloud capacity.

## Source

- Issue on the web: https://www.artificialintelligencemadesimple.com/p/ai-isnt-a-software-business-anymore
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19d8b398eabc9949)
