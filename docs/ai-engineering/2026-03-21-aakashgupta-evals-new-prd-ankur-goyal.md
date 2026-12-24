---
title: "Evals are the new PRD. Here is the playbook with Ankur Goyal"
source: "Product Growth (Aakash Gupta)"
date: 2026-03-21
topic: ai-engineering
tags: [ai-evals, prd, ai-pm, mcp, production-monitoring]
link: "https://www.news.aakashg.com/p/ankur-goyal-podcast"
gmail_thread: "19d0cc5b09f238d4"
---

## Summary

Podcast and write-up with Ankur Goyal, CEO of the eval platform Braintrust, in which
they build an eval from scratch for a Linear task bot wired to Linear's MCP server and
take its score from 0 to 0.75. The newsletter turns it into a playbook: why vibe checks
stop scaling, the data-task-scores model of any eval, the argument that the eval (data
set plus scoring function) is the modern PRD, offline versus online evals and the
flywheel between them, and habits that keep an eval culture alive.

## Key takeaways

- Every eval is three parts: data (inputs, optional ground truth), a task (anything from one model call to a full agent with MCP tools) and scores normalised to 0 to 1; fix whichever part is the bottleneck and rerun.
- The live demo's fixes are a useful checklist: give the model the tools (MCP server), tell it not to ask clarifying questions (post-training makes models ask, which breaks one-shot evals), loosen an over-strict scorer, then add few-shot examples and name the tools to use.
- Prefer categorical scores (full answer with citations / partial / none) or pass/fail over free-form numbers so an LLM judge classifies instead of inventing a number.
- Don't wait for a perfect golden set: generate synthetic questions with a strong model, edit by hand and run the first eval within minutes.
- Offline evals test a hypothesis cheaply (Braintrust customers average 12.8 experiments a day); online evals run the same scorers on production logs, and failing production cases feed back into the offline set. A big offline/online gap is the roadmap.
- Keep some evals failing on purpose and rerun them on each new model; Braintrust shipped its Loop feature only once a new model (Claude 3.7) passed an eval that every earlier model failed.
- The farther builders are from users (healthcare, finance), the more evals matter; teams like Anthropic's Claude Code get away with informal evals because builders are the users.

## Links

- [AI evals with Hamel Husain and Shreya Shankar](https://www.news.aakashg.com/p/hamel-shreya-podcast) — Earlier episode on error analysis and LLM judges. (not read: fetch limit)
- [AI evals part 2 with Hamel and Shreya](https://www.news.aakashg.com/p/hamel-shreya-podcast-2) — Follow-up episode on evals from first principles and error analysis on real traces. (not read: fetch limit)
- [The PM's role in evals](https://www.news.aakashg.com/p/aman-khan-podcast) — Episode on what product managers own in the eval process. (not read: fetch limit)
- [How Linear grows](https://www.news.aakashg.com/p/how-linear-grows) — Deep dive on Linear's growth; the free part covers its history, 18,000+ paying customers and profitability since 2021. (not read: paywall)
- [MCP explainer video](https://www.youtube.com/watch?v=a9wO6GSAoGk) — Video linked where MCP is introduced. (not read: failed)
- [AI evals deep dive](https://www.news.aakashg.com/p/ai-evals) — The newsletter's long guide to the analyse-measure-improve eval lifecycle, synthetic data sets and the continuous improvement flywheel. (not read: fetch limit)
- [The AI PRD](https://www.news.aakashg.com/p/ai-prd) — Why PRDs still matter beside prototypes (hypothesis, strategic fit, test plan, success metrics, side effects) and a short modern template.
- [Product requirements documents](https://www.news.aakashg.com/p/product-requirements-documents-prds) — History of the PRD and a structured way to write one, with examples and common mistakes.
- [AI testing](https://www.news.aakashg.com/p/ai-testing) — Why non-deterministic AI features break classic testing; the framework itself is paywalled. (not read: paywall)
- [AI observability for PMs](https://www.news.aakashg.com/p/ai-pm-observability) — Why tracing is needed beside evals, with a story of a stray "be aggressive" prompt string costing a team two weeks; setup guide paywalled. (not read: paywall)
- [How to build AI products](https://www.news.aakashg.com/p/how-to-build-ai-products) — Argues AI should be built into core workflows rather than bolted on, using Attio's CRM as the example.
- [AI evals explained simply with Ankit](https://www.news.aakashg.com/p/ai-evals-explained-simply) — Earlier episode explaining evals from first principles for PMs. (not read: fetch limit)
- [Braintrust](https://www.braintrust.dev) — The guest's eval and observability platform (experiments, scorers, online evals on logs). (not read: fetch limit)

## Packages and tools

- [Braintrust](https://www.braintrust.dev) — Eval and AI observability platform used in the live demo; dropped per-seat pricing so PMs and domain experts can edit scorers. · area: ai-llm
- [Linear MCP server](https://linear.app/docs/mcp) — MCP server exposing Linear issues and projects to agents; the demo task bot used it. · area: ai-llm

## Worth learning next

- Write a small offline eval (data, task, categorical scorer) for an LLM feature in a Node.js service, then run the same scorer on sampled production logs.
- LLM-as-judge design: categorical rubrics, calibrating judges against human labels.

## Source

- Issue on the web: https://www.news.aakashg.com/p/ankur-goyal-podcast
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19d0cc5b09f238d4)
