---
title: "Return on Tokens (ROT)"
source: "Not Boring"
date: 2026-06-10
topic: business-strategy
tags: [ai-industry, ai-agents, ai-costs, enterprise-ai]
link: "https://www.notboring.co/p/return-on-tokens-rot"
gmail_thread: "19eb2b8806ed113a"
---

## Summary

Packy McCormick hosts a guest essay co-written with Markie Wagner, founder of Poetic (backed by Founders Fund, Kleiner Perkins, Genius Ventures and OpenAI). It argues that "tokenmaxxing", where companies reward employees for spending as many AI tokens as possible, was a mass delusion, and that the right metric is Return on Tokens: the value of output against token cost. Her deeper claim is that agents are the wrong architecture for most repetitive business work; AI should act as a compiler that turns a business's written and tacit rules into deterministic code, which then runs cheaply and is only regenerated when the world changes. The essay ends as a pitch for Poetic, which does this for insurers and fintechs.

## Key takeaways

- ROT = (value of output − cost of tokens) / cost of tokens × 100. You raise it by producing more valuable output or by spending fewer tokens, ideally both.
- "AI is a compiler, not a runtime": thinking is expensive but rare, doing is cheap and endless. Let agents write code, let code do the work, and call the model again only when the rules change. Why use a prompt to add two numbers?
- Three structural reasons agents show negative ROT: they can't reach the "nines" of accuracy long-running work needs (80% is fine for a prototype, useless for fraud or underwriting); engineers don't know the thousands of tacit rules that live in operators' heads; and most deployments have no clear goal to hill-climb against, so output decays into slop.
- Example cited: an enterprise fraud agent at about 50% accuracy, where established systems reach 99%.
- The backlash: Uber reportedly burned its 2026 Claude Code budget by April, Amazon shut its AI usage leaderboard, and leaders at Legora, Ramp and Palantir called token leaderboards wasteful; Sam Altman admitted waste is a "huge issue".
- Cost-cutting via routing (frontier models for hard reasoning, cheap open-weight models for the rest) is a start, but plain code is cheaper still.
- Every boom has its vanity metric: miles of railway track, dot-com eyeballs, 2010s gross revenue, and now tokens spent. The test is always whether it converts into returns.
- Once a process runs as code with a full log, changes become testable by backtesting and shadow runs ("what if we approved every dispute under $25?").

## Links

- [Markie Wagner on X](https://x.com/markiewagner) — The co-author's profile. (not read: failed)
- [Choose Good Quests (Founders Fund)](https://foundersfund.com/2023/06/choose-good-quests/) — Wagner's earlier essay on picking ambitious missions; the URL now shows a Founders Fund event page (Hereticon II) instead of the essay.
- [Amazon shuts down its AI leaderboard (Business Insider)](https://www.businessinsider.com/amazon-ai-leaderboard-tokenmaxxing-2026-5) — Report that Amazon dropped its internal ranking of AI token usage. (not read: failed)
- [Legora CTO on tokenmaxxing (Business Insider)](https://www.businessinsider.com/legora-cto-tokenmaxxing-jacob-lauritzen-encourage-ai-usage-2026-6) — Jacob Lauritzen tells Harry Stebbings that token leaderboards just make people burn tokens to look good. (not read: failed)
- [Veeral Patel on the "Token Casino"](https://x.com/vral/status/2064067264991654236) — Ramp's take that AI tools wrap useful software in mechanics that make spending feel like progress, starting by abstracting the money. (not read: failed)
- [Alex Karp on TBPN](https://x.com/jawwwn_/status/2062631893900607504) — Palantir's CEO compares tokenmaxxing to an addiction. (not read: failed)
- [Brian Armstrong on model routing](https://x.com/brian_armstrong/status/2063782620815876515) — Coinbase's CEO on routing work between frontier and cheaper open models. (not read: failed)
- [OpenRouter model rankings](https://openrouter.ai/rankings) — Usage rankings by model, cited to show the shift to cheap Chinese open-weight models alongside consumption pricing. (not read: failed)
- [Poetic](https://poetic.com/) — Wagner's company: it learns a firm's procedures from SOPs, recordings and expert feedback, then runs multi-step processes such as fraud and dispute handling consistently, adapting when systems change and keeping data in the customer's environment.

## Packages and tools

- [OpenRouter](https://openrouter.ai/) — API gateway that routes requests across many LLM providers and publishes usage rankings. · area: ai-llm
- [Poetic](https://poetic.com/) — Platform that compiles business processes into deterministic code that re-generates itself when inputs change. · area: ai-llm

## Worth exploring next

- Designing LLM features as "compile once, run as code": using models to generate rules, validators or workflows that run without per-request tokens.
- Measuring LLM feature ROI in a backend: cost per request, accuracy evals and model routing.

## Source

- Issue on the web: https://www.notboring.co/p/return-on-tokens-rot
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19eb2b8806ed113a)
