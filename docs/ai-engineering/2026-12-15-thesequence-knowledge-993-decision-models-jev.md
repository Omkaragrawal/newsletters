---
title: "The Sequence Knowledge - Issue #993: Decision Models: Inside Jev and the System One Thesis"
source: "TheSequence"
date: 2026-12-15
topic: ai-engineering
tags: [decision-models, structured-output, evals, ai-product]
link: "https://thesequence.substack.com/p/the-sequence-knowledge-issue-993"
gmail_thread: "1a27998878085504"
---

## Summary

The second part of TheSequence's series on decision models looks at Jev, TypeSafe's "System One" model, which takes application state, a typed question and the allowed answers, and returns probabilities that ordinary code can branch on. The free part frames it with a support-ticket example: the workflow needs a queue, an urgency level and an escalation flag, not a well-written paragraph. The rest (question forms, calibration, where restricted answer spaces break) is paywalled.

## Key takeaways

- A valid answer is not a correct one: a typed output contract guarantees the shape of the result, so confidence, calibration and the answer space itself still have to be tested.
- The product is the output contract, not the cognitive metaphor: context plus a typed question plus permitted answers in, probabilities out.
- The opportunity is many small, inspectable judgments embedded across a workflow (routing, urgency, escalation) instead of free-text generation.
- Jev offers three question forms (Choice, Score and Noul); fast decisions still need computation behind them.

## Links

- [The Sequence Knowledge #993: Decision Models: Inside Jev and the System One Thesis](https://thesequence.substack.com/p/the-sequence-knowledge-issue-993) — The issue itself; the free part introduces the output-contract framing and the support-ticket example, and the rest of the analysis is for paid subscribers. (not read: paywall)
- [The Sequence Knowledge #988: the rise of decision models](../ai-engineering/2026-12-08-thesequence-knowledge-988-rise-of-decision-models.md) — The first part of the series, filed earlier.

## Worth learning next

- Calibration checks (reliability diagrams, expected calibration error) for classifier-style LLM calls
- Constrained decoding and enum outputs as a cheaper version of the same contract
- Designing answer spaces that include "unknown" or "escalate"

## Source

- Issue on the web: https://thesequence.substack.com/p/the-sequence-knowledge-issue-993
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a27998878085504)
