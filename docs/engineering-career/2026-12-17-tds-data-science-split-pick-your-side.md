---
title: "TDS Daily: Data science split. Pick your side (plus 5 ways to build an AI-native team)"
source: "Towards Data Science"
date: 2026-12-17
topic: engineering-career
tags: [career, ai-adoption, prompting, retrieval, agents]
link: ""
gmail_thread: "1a28115fe08ac8bc"
---

## Summary

A Towards Data Science daily digest. The lead argues data science has split into an analytics track and an ML engineering track, with three questions to pick a side. A second piece lists five practices for an AI-native team, and an editor's pick from The New Stack argues agents should get a full search toolkit, not just vector search. Also: Shopify's 20 MB multiplayer WebGPU game, federated learning for generative AI, and repeats from earlier digests.

## Key takeaways

- Give agents the whole search toolkit, not only vectors: exact matching, filters, lexical search, grouping, aggregation and tunable ranking, plus schema descriptions that teach the agent how to use them; relevance (complete, fresh, accurate, well ranked) is the moat, and running search close to the data keeps it cheap.
- An AI-native team needs a shared prompt structure (RACE: Role, Ask, Context, Expectation), matching models to tasks, basic AI literacy about hallucinations, governance (approved tools, permitted data, required human review, no-go areas) and continuous learning through office hours and shared prompts.
- Data science now splits into analytics (SQL, A/B tests, product metrics) and ML engineering (production Python, deployment, system design); choose by what work you enjoy, what your recent experience supports and where you want to go.
- Shopify fit a multiplayer 3D browser game under 20 MB at high frame rates using one uber shader, merged meshes, KTX2-compressed textures and agents running optimisation loops on real phones.

## Links

- [Data Science Has Split in Two: 3 Questions to Pick Your Side](https://towardsdatascience.com/data-science-has-split-in-two-3-questions-to-pick-your-side/) — Describes the analytics track and the ML engineering track and three questions (what you enjoy, what your experience supports, where you want to go) for choosing.
- [5 Practices to Build an AI-Native Team, From RACE Prompts to Governance](https://towardsdatascience.com/5-practices-to-build-an-ai-native-team-from-race-prompts-to-governance/) — A shared RACE prompt structure, model-task matching, AI literacy, governance rules and continuous learning habits.
- [Relevance Is Your Moat. Why Limit AI Agents to Vector Search?](https://thenewstack.io/relevance-is-your-moat/) — Argues agents can act as expert searchers and should get exact match, filters, lexical search, grouping, aggregation and custom ranking with schema descriptions, running close to the data.
- [How Shopify Fit a Multiplayer 3D Game Into a 20 MB Browser Download](https://thenewstack.io/shopify-webgpu-skateboarding-game/) — The New Stack on Shopify's Black Friday WebGPU skatepark game and the asset and shader tricks behind its size. (not read: from issue text)
- [Federated Learning for Generative AI, Explained](https://towardsdatascience.com/federated-learning-for-generative-ai-explained/) — Explainer on training generative models across devices or organisations without centralising data. (not read: from issue text)
- [Route Agent Tasks to Models in Plain Language](https://codecut.insightmediagroup.io/quick-tips-herdr-keep-coding-agents-running-after-you-close-the-terminal) — CodeCut quick tip on a tool for routing coding-agent tasks to models and keeping agents running after the terminal closes. (not read: from issue text)
- [ShipAI: qikly](https://towardsdatascience.com/qikly/) — Reader project shown in TDS's ShipAI showcase. (not read: from issue text)
- [I Built 20+ Pipelines in 3 Months With LLMs. Design Became the Hard Part](https://towardsdatascience.com/i-built-20-pipelines-in-3-months-with-llms-design-became-the-hard-part/) — Repeat from the previous digest: with LLMs, execution is cheap and design is the bottleneck.
- [How to Fix Power BI Matrix Totals That Don't Match the Column Sums](https://towardsdatascience.com/how-to-fix-power-bi-matrix-totals-that-dont-match-the-column-sums/) — Repeat from the previous digest. (not read: from issue text)

## Packages and tools

- [WebGPU](https://www.w3.org/TR/webgpu/) — Browser GPU API behind Shopify's 3D game. · area: frontend-ui

## Worth learning next

- Expose structured search tools (filters, exact match, aggregations) to an agent alongside vector search, with schema descriptions in the tool definitions.
- Write a short team AI governance note: approved tools, data that may be sent, and which changes need human review.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a28115fe08ac8bc)
