---
title: "What OpenAI and Google engineers learned deploying 50+ AI products in production"
source: "Lenny's Newsletter"
date: 2026-01-11
topic: ai-engineering
tags: [ai-product, evals, agents, human-in-the-loop, ai-adoption]
link: "https://www.lennysnewsletter.com/p/what-openai-and-google-engineers-learned"
gmail_thread: "19bad452ea81f628"
---

## Summary

Podcast episode with Aishwarya Naresh Reganti and Kiriti Badam, who have helped ship more than 50 enterprise AI products at OpenAI, Google, Amazon and Databricks. The topics: two ways AI products differ from normal software, patterns that separate teams that succeed from those that struggle, their iterative build framework, why trust and reliability drive adoption, misconceptions about evals, and the skills builders need now. The written takeaways on the web are for paid subscribers, so this note leans on the free companion article that lays out their framework (CC/CD) and on the production-agents study they cite.

## Key takeaways

- AI products differ in two ways: outputs are non-deterministic (design for likely, not guaranteed, behaviour) and every bit of agency you give the system costs you control, so autonomy has to be earned version by version.
- Their CC/CD loop (continuous calibration, continuous development): start low-agency/high-control, build a 20-100 example reference set, log every interaction, add guardrails and human hand-offs, write app-specific evals, ship to a small cohort, then review the worst-scoring live cases, catalogue error patterns and fix prompts, retrieval or models.
- Example ladder for support automation: v1 routes tickets (metric: routing accuracy), v2 drafts answers from SOPs for human review (metric: retrieval quality), v3 auto-resolves scoped tickets with human fallback.
- Production reality check from the MAP study they cite: 68% of production agents run at most 10 steps before a human steps in, 70% prompt off-the-shelf models instead of fine-tuning, and 74% rely mainly on human evaluation.
- Evals are not a cure-all: live proxies (human reroutes, thumbs up/down, conversation length) and manual review of failures matter as much as offline scores.
- Trust failures have legal cost: the Air Canada case, where an airline was held liable for its chatbot's wrong advice, is cited as the reason reliability work is not optional.

## Links

- [Why your AI product needs a different development lifecycle](https://www.lennysnewsletter.com/p/why-your-ai-product-needs-a-different) — The guests' free article describing CC/CD, the agency-control trade-off, and v1-v3 ladders for support, marketing and coding assistants, with the metric to track at each step.
- [Measuring Agents in Production (MAP)](https://arxiv.org/abs/2512.04123) — Study from Matei Zaharia's lab of 20 case studies and 86 practitioners in 26 domains; production agents are simple and controllable, mostly prompted off-the-shelf models with human evaluation.
- [Awesome generative AI guide](https://github.com/aishwaryanr/awesome-generative-ai-guide) — Aishwarya's curated repo of learning paths, free courses, monthly paper summaries and role-based interview prep for generative AI.
- [LevelUp Labs](https://levelup-labs.ai/) — The guests' AI consultancy offering engineering, strategy and training, plus courses and a practitioner community.
- [The coming AI security crisis](https://www.lennysnewsletter.com/p/the-coming-ai-security-crisis) — Sander Schulhoff argues bought guardrails do not stop prompt injection, browser agents can be hijacked by hidden page text, and teams need classic security people working with AI people.
- [The AI-native startup (Dan Shipper)](https://www.lennysnewsletter.com/p/inside-every-dan-shipper) — Every's 15-person company runs several products with agent-written code; argues every company needs an AI operations lead and that generalists gain as everyone manages AI tools.
- [Semantic diffusion](https://martinfowler.com/bliki/SemanticDiffusion.html) — Martin Fowler's term for a well-defined word losing its meaning as it spreads through hype; used here for words like "agent" and "evals".
- [LMArena](https://lmarena.ai) — Crowd-voted leaderboard comparing chat models head to head. (not read: failed)
- [Artificial Analysis provider leaderboard](https://artificialanalysis.ai/leaderboards/providers) — Compares API providers across 500+ model endpoints on price, latency, speed and context window.
- [Why humans are AI's biggest bottleneck (Alexander Embiricos)](https://www.lennysnewsletter.com/p/why-humans-are-ais-biggest-bottleneck) — OpenAI's Codex lead on 20x Codex growth and building the Sora Android app in 18 days; the bottleneck is moving from writing code to reviewing it.
- [Air Canada held liable for its chatbot](https://www.bbc.com/travel/article/20240222-air-canada-chatbot-misinformation-what-travellers-should-know) — BBC piece on an airline found liable for wrong advice its support chatbot gave a passenger, and what it means for travellers. (not read: failed)
- [We replaced our sales team with 20 AI agents (Jason Lemkin)](https://www.lennysnewsletter.com/p/we-replaced-our-sales-team-with-20-ai-agents) — SaaStr runs go-to-market with 20 agents and 1.2 humans; predicts most SDR roles disappear; full takeaways are paid.

## Packages and tools

- [Wispr Flow](https://wisprflow.ai) — Voice dictation app named as a favourite tool. · area: utilities
- [Raycast](https://www.raycast.com) — macOS launcher and productivity tool named as a favourite. · area: utilities
- [Artificial Analysis](https://artificialanalysis.ai/) — Benchmarks for model and API provider price, speed and latency. · area: ai-llm

## Worth learning next

- Apply the v1-v3 agency ladder to an LLM feature on a Node.js backend: start with classification or routing, log every call, and only add autonomous actions once a reference set and live metrics exist.
- Read the MAP paper's section on how teams evaluate agents and compare it with your own eval setup.

## Source

- Issue on the web: https://www.lennysnewsletter.com/p/what-openai-and-google-engineers-learned
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19bad452ea81f628)
