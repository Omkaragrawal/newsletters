---
title: "How to create a good LLM judge"
source: "System Design One"
date: 2026-09-30
topic: ai-engineering
tags: [llm-as-judge, evals, error-analysis, evaluation-metrics]
link: "https://newsletter.systemdesign.one/p/how-to-build-llm-judge"
gmail_thread: "1a0f245c1f571584"
---

## Summary

A guest post by Hamel Husain on building an LLM judge and validating it against human labels, in six steps: pick a specific failure found through error analysis of real traces, establish a human standard with one domain expert giving Pass/Fail plus a critique, write a judge prompt from those labelled examples, validate on held-out data with separate failure and pass rates, choose the judge model by agreement with human labels, and keep re-checking as the product changes. It warns that high agreement can hide a useless judge. Opens with a sponsor block.

## Key takeaways

- Start from error analysis: collect ~100 diverse traces, read at least 30 yourself and note what looks wrong before asking an agent, then group failures and count them.
- Use code for rule-based checks (format, presence of a link) and an LLM judge only for meaning-dependent ones (does the source support the claim?).
- Use binary Pass/Fail with a written critique, not 1-5 scales; one judge per failure type.
- Split labels into train (10-20%, few-shot examples), dev (40-45%, iterate) and test (40-45%, run once after freezing the prompt); aim for 30-50 Pass and 30-50 Fail in dev and test.
- Report true positive rate (failures caught) and true negative rate (passes kept) separately with counts; a judge that always says Pass on 5% failures has 95% accuracy and 0% TPR.
- Give the judge only the trace evidence relevant to its check; extra context can hurt.
- Generic metrics like "helpfulness" can score well while your real failure (unsupported claims) goes unchecked; use them only to find outputs to read.
- Re-validate when models, users or criteria change; criteria drift is normal.

## Links

- [How to create a good LLM judge](https://newsletter.systemdesign.one/p/how-to-build-llm-judge) — the post itself; links to the author's LLM judge guide, Evals FAQ and course were tracking redirects that could not be resolved.

## Worth learning next

- Confidence intervals for small eval sets.
- Building a trace review tool for domain experts.

## Source

- Issue on the web: https://newsletter.systemdesign.one/p/how-to-build-llm-judge
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0f245c1f571584)
