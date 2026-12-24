---
title: "Building AI product sense, part 2"
source: "Lenny's Newsletter"
date: 2026-02-10
topic: engineering-career
tags: [ai-product, guardrails, hallucinations, llm-cost, product-management]
link: "https://www.lennysnewsletter.com/p/building-ai-product-sense-part-2"
gmail_thread: "19c47fd189f5e1fa"
---

## Summary

Marily Nika, a long-time AI PM at Google and Meta, gives a weekly 15-minute ritual for building "AI product sense": knowing what a model can do, where it fails, and designing the product around that. The post is framed by Meta's new "Product Sense with AI" PM interview, where candidates are judged on how they handle a model that is guessing. It has three steps: map the failure modes by deliberately provoking them, define a minimum viable quality (MVQ) with a cost envelope, and design guardrails where behaviour breaks. The email cuts off partway into the guardrails section (paid).

## Key takeaways

- Provoke three failure types on purpose each week: ask for something obviously wrong (a messy Slack thread turned into "strategic decisions" produces a confident, invented roadmap), something ambiguous ("summarise this PRD for the VP"), and something unexpectedly hard (group 40 bugs into themes and a roadmap) to find where the model breaks first.
- Re-run the failing input with one line describing good behaviour ("only include items explicitly mentioned; otherwise say Not enough information") and compare outputs side by side; the difference becomes a product requirement.
- MVQ has three bars: acceptable, delight and do-not-ship. Rule of thumb from speech recognition: 8 to 9 of 10 attempts working without retry feels magical; 1 in 5 needing a retry erodes trust fast. Lab accuracy over 90% can collapse in a real kitchen.
- Estimate a cost envelope early: per-call cost x calls per user x heavy-user worst case. Example: meeting notes at about $0.02 per transcript, 20 meetings a month is about $0.40 per user, 100 meetings is $2; caching and smaller models for low-stakes calls can bring it to about $0.25 to $0.30.
- Many trust bugs are fixed by a guardrail, not a better model: a thread summariser that invented action-item owners was fixed by one system-prompt rule (assign an owner only if someone volunteers or confirms; otherwise surface themes and ask).

## Links

- [Building AI product sense, part 1](https://www.lennysnewsletter.com/p/how-to-build-ai-product-sense) — The first part of the series on understanding model behaviour as a core PM skill. (not read: fetch limit)
- [NotebookLM](https://notebooklm.google.com/) — Google's source-grounded notebook, used in the ambiguity ritual: upload a PRD and ask for an exec summary with top risks to see where intent is missed. (not read: fetch limit)

## Packages and tools

- [NotebookLM](https://notebooklm.google.com/) — Google's AI notebook that answers and summarises over uploaded documents. · area: ai-llm

## Worth learning next

- Turning provoked failure cases into an eval set (golden inputs plus expected "I don't know" behaviour) that runs in CI for an LLM feature.
- Per-feature LLM cost modelling: caching, model routing for low-stakes calls, and tracking cost per active user.

## Source

- Issue on the web: https://www.lennysnewsletter.com/p/building-ai-product-sense-part-2
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19c47fd189f5e1fa)
