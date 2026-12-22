---
title: "The Sequence Opinion - Issue #995: How Much Data Is in Two Words?"
source: "TheSequence"
date: 2026-12-17
topic: ai-engineering
tags: [agent-evals, evals, distillation, llm-training, benchmarks]
link: "https://thesequence.substack.com/p/the-sequence-opinion-issue-995-how"
gmail_thread: "1a283adb36621847"
---

## Summary

An opinion essay on synthetic data: extra compute can now improve the training examples as well as the weights, which blurs the old data-versus-compute trade-off. It opens with a τ-bench study where simulated customers made an airline and retail agent look much better than real people did, then (per its outline) moves through augmentation, Self-Instruct, reasoning distillation, rephrasing, atomic fact synthesis and AlphaGeometry. The argument it builds to is that as synthetic data gets cheap, the original human record of a failure becomes more valuable, not less. Paid post: only the free preview is covered.

## Key takeaways

- Simulated users flatter agents: on τ-bench, a GPT-5.2 agent succeeded 63.6% of the time with 451 real people playing customers across 165 tasks, but up to 77.8% with LLM-simulated customers. Evaluate agents against real or realistic users before trusting a simulator's score.
- Simulators are too cooperative: in the study's example the simulated passenger apologises and helps, while the real person just repeats "Wrong reservation." Terse, unhelpful real behaviour is exactly what an agent needs to learn to recover from.
- Synthetic generation, rephrasing and verification can make data more accurate, but a proof, a preference and a policy judgement are different kinds of tokens; only some can be safely manufactured.
- Keep and label your real failure transcripts: they are the seed you multiply synthetic examples from, and their value goes up as synthetic data gets cheaper.

## Links

- [The Sequence Opinion #995](https://thesequence.substack.com/p/the-sequence-opinion-issue-995-how) — The essay itself; the τ-bench user-simulation paper and its appendix are linked in the email only through Substack redirects, so they aren't listed here. (not read: from issue text)

## Worth learning next

- Building an eval set from real production conversations (anonymised) for any LLM feature you ship, and comparing it with simulated-user evals.
- How τ-bench style agent benchmarks are structured: tasks, tools, user simulators and pass criteria.

## Source

- Issue on the web: https://thesequence.substack.com/p/the-sequence-opinion-issue-995-how
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a283adb36621847)
