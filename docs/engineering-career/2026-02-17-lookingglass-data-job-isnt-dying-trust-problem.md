---
title: "The Data Job isn't Dying Because the Trust Problem is Exploding"
source: "The Looking Glass (Julie Zhuo)"
date: 2026-02-17
topic: engineering-career
tags: [data-teams, ai-and-jobs, analytics, decision-making]
link: "https://opinionatedintelligence.substack.com/p/the-data-job-isnt-dying-because-the"
gmail_thread: "19c6c7775f68f5ef"
---

## Summary

Julie Zhuo cross-posts a piece from her data-and-AI newsletter, Opinionated Intelligence, arguing that AI will not kill data jobs. As with dashboards 15 years ago, cheaper analysis raises demand. Because data can look right and still be wrong, the bottleneck moves from producing answers to judging which answers to trust, and the data role shifts from fast execution to curation and accountable interpretation.

## Key takeaways

- Code correctness is mostly observable (tests pass, payments go through); data can run without errors, look polished and still be wrong, so trust needs checking the steps, not just the output.
- When analysis was queue-bound (one analyst with 16 waiting requests meant about three weeks per new question), speed was the limit; AI can answer thousands a day, so judgment becomes the constraint and conflicting dashboards multiply.
- Four questions for judging an analysis: are the assumptions valid, is the data lineage stable, is the signal real or noise, and does the explanation fit what we know about the business?
- The emerging role is a "data curator": knows the canonical metrics and authoritative tables, spots outputs that clash with institutional knowledge or are true but irrelevant, and knows who should act on what.
- Example: for "why did retention drop?", AI offers five plausible stories; a curator knows about a logging schema change, a redefined active-user metric and one big churned customer, so they rule out one story, mark three as misleading and act on one, then fix semantic definitions so future AI answers improve.
- Abundant answers make trust the scarce resource; the future data leader is the person whose judgment others rely on, not the fastest producer.

## Links

- [Opinionated Intelligence](https://opinionatedintelligence.substack.com/p/the-data-job-isnt-dying-because-the) — The original post on Zhuo's data-and-AI newsletter; same text as the cross-post summarised above.

## Worth exploring next

- Semantic layers and metric definitions (dbt metrics, data contracts) as the base that makes AI-generated analysis trustworthy.
- Data lineage and observability: how schema or logging changes silently break downstream numbers.

## Source

- Issue on the web: https://lg.substack.com/cp/188281093
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19c6c7775f68f5ef)
