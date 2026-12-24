---
title: "The Sequence AI of the Week #903: Laguna, the 118 Billion Parameters that Walks Into a Trillion-Parameter Bar"
source: "TheSequence"
date: 2026-07-29
topic: ml-fundamentals
tags: [code-models, open-weights, benchmarks, model-releases, coding-agents]
link: "https://thesequence.substack.com/p/the-sequence-ai-of-the-week-903-laguna"
gmail_thread: "19fad9bcaa4f36cc"
---

## Summary

TheSequence looks at Poolside's Laguna S 2.1, a 118B-parameter open-weight coding model that sits well above the usual "bigger scores higher" trend line on agentic coding benchmarks. Plotting disclosed-size open-weight models by parameter count against Terminal-Bench 2.1 gives a tidy upward slope, and Laguna is the outlier. Because results this good usually mean a broken eval, Poolside published every trajectory from every trial in its final evaluation set so anyone can check what the model actually did. The analysis of Poolside itself and of why the model works (the article hints the answer is not the architecture) is paywalled.

## Key takeaways

- Parameter count is a weak predictor of agentic coding ability: Laguna S 2.1 (118B) scores 70.2% on Terminal-Bench 2.1, ahead of DeepSeek-V4-Pro-Max (1.6T, 64.0), Inkling (975B, 63.8) and Nemotron 3 Ultra (550B, 56.4).
- On the harder, less saturated DeepSWE benchmark the gap is far wider: 40.4 for Laguna versus 9.0 for DeepSeek-V4-Pro-Max, which is roughly a 13x size deficit paired with a 4x score lead.
- Publishing full eval trajectories is a credibility move worth copying: when a result looks too good, letting readers inspect every run answers "did you break the eval?" better than a headline number.
- For self-hosting coding agents, a mid-size open model can beat much larger ones, which changes the GPU and cost maths.

## Links

- [Introducing Laguna S 2.1 (Poolside)](https://poolside.ai/blog/introducing-laguna-s-2-1) — Poolside's announcement of the model the issue analyses. (not read: fetch limit)
- [TheSequence AI of the Week #903](https://thesequence.substack.com/p/the-sequence-ai-of-the-week-903-laguna) — The full analysis; only the benchmark chart and opening paragraphs are free. (not read: paywall)

## Packages and tools

- [Laguna S 2.1](https://poolside.ai/blog/introducing-laguna-s-2-1) — Poolside's 118B open-weight coding model with published eval trajectories. · area: ai-llm
- [Terminal-Bench](https://www.tbench.ai/) — Benchmark for agents completing tasks in a terminal; version 2.1 is used here. · area: ai-llm

## Worth learning next

- How agentic coding benchmarks (Terminal-Bench, SWE-bench variants, DeepSWE) are built and how they saturate.
- What drives coding-model quality beyond size: RL on verifiable tasks, data curation and agent harness training.

## Source

- Issue on the web: https://thesequence.substack.com/p/the-sequence-ai-of-the-week-903-laguna
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19fad9bcaa4f36cc)
