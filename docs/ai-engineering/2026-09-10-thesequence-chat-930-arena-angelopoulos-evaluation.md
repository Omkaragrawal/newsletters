---
title: "The Sequence Chat - Issue 930: Arena's Anastasios Angelopoulos on Chatbot Arena, Evaluation, and What Models Actually Do"
source: "TheSequence"
date: 2026-09-10
topic: ai-engineering
tags: [evals, leaderboards, agent-costs, model-selection]
link: "https://thesequence.substack.com/p/the-sequence-chat-issue-930-arenas"
gmail_thread: "1a08b0b4b87376b8"
---

## Summary

An interview with Anastasios Angelopoulos, co-founder and CEO of Arena (formerly Berkeley's Chatbot Arena). He explains how pairwise human-preference battles started, what an Arena score now measures, how to read confidence intervals, how style and factuality are separated, why Agent Arena reports cost per task, how AutoEval scores new models before votes arrive, and what remains hard in evaluating agents.

## Key takeaways

- When two models' confidence intervals overlap on a leaderboard, treat them as indistinguishable on the available data; don't pick a model on a small score gap.
- Cost per successful task is more informative than price per token, because models consume very different token counts for the same task; compare on a performance-cost frontier.
- Human preference rewards style, confidence and length, so Arena controls for style and verbosity and adds factuality as a separate signal; there is no neutral universal weighting.
- Day-1 scores for new models come from AutoEval, a reward model recalibrated weekly so it doesn't encode stale preferences.
- As agents become multi-tool and routed, evaluation has to cover harnesses and tools, not just the base model; the "single best model" idea is weakening.
- Open problems: defining utility, personalized evaluations, long-horizon agents, and separating a model from its scaffolding.
- Conformal prediction (Vladimir Vovk's work) is his main influence for reasoning about reliability and uncertainty.

## Links

- [The Sequence Chat #930](https://thesequence.substack.com/p/the-sequence-chat-issue-930-arenas) — The full interview (sent in full by email).

## Worth learning next

- Build a small internal eval for your own tasks that tracks cost per successful task across models.
- Conformal prediction basics for putting calibrated uncertainty on model outputs.

## Source

- Issue on the web: https://thesequence.substack.com/p/the-sequence-chat-issue-930-arenas
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a08b0b4b87376b8)
