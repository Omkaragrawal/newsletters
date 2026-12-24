---
title: "What It Actually Takes to Trust AI With Your Data"
source: "The Looking Glass (Julie Zhuo)"
date: 2026-03-26
topic: ai-engineering
tags: [analytics, ai-agents, context-engineering, evals, semantic-layer]
link: "https://lg.substack.com/cp/192244974"
gmail_thread: "19d2bb3e7ed5df95"
---

## Summary

Julie Zhuo (cross-posted from her Opinionated Intelligence newsletter) argues that AI data analysts fail on business context, not intelligence. In her test of 50 real user questions on a clean warehouse with a semantic layer, a frontier model got just over 80% right; adding the right context took the same model and data to 98%. The misses were context errors such as counting sign-ins as signups or using a rolling 28-day window when the business meant a calendar month. She lists the knowledge good human analysts carry and five steps to give it to an AI system, ending with a plug for her product, Sundial.

## Key takeaways

- 70-85% accuracy (what vendors report for analytics agents) is not good enough for business users asking questions in chat; the gap to about 98% came from context, not a bigger model.
- Typical failures are definitional: wrong event for a metric, wrong time window, mixing cumulative and daily counts, or missing that a metric definition changed weeks ago.
- What a good analyst knows that a model doesn't: which metrics are canonical, what changed in the business, how to scope a question around the decision it serves, and what past analyses found.
- Five steps: a "golden set" of canonical metric definitions, a machine-readable log of business changes, captured analyst playbooks, stored conclusions of past investigations, and accuracy tracked over time.
- Adding context has a ceiling and can regress other answers, so treat it as a loop: enrich context, measure accuracy on a fixed question set, study failures, decide what to add next.

## Links

- [Opinionated Intelligence](https://opinionatedintelligence.substack.com) — Zhuo's newsletter on data and AI, where this post first appeared.
- [The Data Job isn't Dying Because the Trust Problem is Exploding](https://opinionatedintelligence.substack.com/p/the-data-job-isnt-dying-because-the) — Her earlier essay, linked here when discussing whether AI analysis is becoming more or less trustworthy; summarised in [this note](../engineering-career/2026-02-17-lookingglass-data-job-isnt-dying-trust-problem.md).

## Packages and tools

- [Sundial](https://sundial.ai/) — The author's AI data-analysis product, promoted at the end of the post. · area: ai-llm

## Worth learning next

- Building an eval set of real user questions for any LLM feature, and tracking accuracy per release.
- Semantic layers and metric stores (for example dbt's semantic layer) as the context source for text-to-SQL agents.

## Source

- Issue on the web: https://lg.substack.com/cp/192244974
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19d2bb3e7ed5df95)
