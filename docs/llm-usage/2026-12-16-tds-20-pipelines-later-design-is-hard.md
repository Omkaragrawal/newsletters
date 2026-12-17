---
title: "TDS Daily: 20 pipelines later, design is hard (plus fixing Power BI totals)"
source: "Towards Data Science"
date: 2026-12-16
topic: llm-usage
tags: [ai-assisted-development, data-pipelines, data-modelling, agents, evaluation]
link: ""
gmail_thread: "1a27befd9408c814"
---

## Summary

A Towards Data Science daily digest. The lead is a data scientist's account of building more than 20 pipelines in three months with LLMs, where execution became easy and design became the bottleneck. Also: fixing Power BI matrix totals that don't match column sums, plus repeats of the correlation-matrix, expertise-layer and PipelineSleuth pieces from earlier digests.

## Key takeaways

- When LLMs make building cheap, the hard part moves upstream: start each pipeline from the business question, not the tool, because a fast build of the wrong thing is still wrong.
- Split the work: deterministic pipelines for facts and numbers, agents only for interpretation on top of them.
- Define a field-level source of truth for every value that crosses systems, or LLM-built pipelines will happily produce conflicting versions of the same number.
- Manual overrides need their own tools with access control and audit logs, not ad hoc edits.
- BI totals often disagree with visible sums because the total row recomputes the measure over the whole context rather than summing the rows; the fix is to make the measure sum over the rows explicitly.

## Links

- [I Built 20+ Pipelines in 3 Months With LLMs. Design Became the Hard Part](https://towardsdatascience.com/i-built-20-pipelines-in-3-months-with-llms-design-became-the-hard-part/) — A first data scientist at a startup used LLMs to build reporting, cross-system data flows, override tools and onboarding automation without waiting on data engineers; the lesson is that questions and design, not execution, now limit the work, with deterministic pipelines for facts, agents for interpretation, field-level sources of truth and audited overrides.
- [How to Fix Power BI Matrix Totals That Don't Match the Column Sums](https://towardsdatascience.com/how-to-fix-power-bi-matrix-totals-that-dont-match-the-column-sums/) — Explains why matrix totals in Power BI can differ from the sum of visible values and how to rewrite the measure so they match. (not read: from issue text)
- [Identical Correlation Matrices Hid a 32.6-Point MLP Accuracy Gap](https://towardsdatascience.com/identical-correlation-matrices-hid-a-326-point-mlp-accuracy-gap/) — Repeat from the previous day's digest: five datasets with the same correlations give one MLP accuracies from about 66% to 99%.
- [Turn Company Knowledge Into an AI Advantage With a 5-Level Expertise Layer](https://towardsdatascience.com/turn-company-knowledge-into-an-ai-advantage-with-a-5-level-expertise-layer/) — Repeat: five levels of company knowledge for AI, from documents to recorded judgment.
- [Why an AI Agent's First Fix Failed Its Test (PipelineSleuth)](https://towardsdatascience.com/why-an-ai-agents-first-fix-failed-its-test-pipelinesleuth/) — Repeat: an agent that diagnoses data pipeline failures proposed a fix to the wrong function, which its pytest run caught. (not read: from issue text)

## Packages and tools

- [Power BI](https://www.microsoft.com/power-platform/products/power-bi) — Microsoft BI tool whose matrix totals the article fixes. · area: utilities

## Worth learning next

- Write down field-level sources of truth (which system owns each field) before letting an agent build integrations between systems.
- Pattern: deterministic data layer plus LLM interpretation layer, with evals on the interpretation only.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a27befd9408c814)
