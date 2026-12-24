---
title: "The Sequence Knowledge - Issue 916: From Thinking Longer to Learning Better"
source: "TheSequence"
date: 2026-08-18
topic: ml-fundamentals
tags: [distillation, test-time-compute, reasoning-models, llm-cost]
link: "https://thesequence.substack.com/p/the-sequence-knowledge-issue-916"
gmail_thread: "1a0149670f74ebbd"
---

## Summary

Part of TheSequence's distillation series, this issue introduces test-time compute distillation: training a model to produce in one forward pass what it otherwise only reaches by thinking longer (chains of thought, sampling many candidates and voting, tree search, self-verification). Free preview only: the email stops after the opening, which frames the teacher as the same network given more inference time, so the model is distilled into itself.

## Key takeaways

- Test-time compute is the third scaling axis after parameters and data: more sampling, voting and search at inference raise accuracy without changing weights, but you pay for that extra cognition on every request.
- If a model needs 16 samples plus a majority vote to answer a class of question reliably, the sample-and-vote ensemble is effectively a better model; distilling its outputs back into the weights amortises that inference cost.
- Unlike classic distillation, the teacher isn't a bigger network: it's the same model with more thinking time.

## Links

- [The Sequence Knowledge #916](https://thesequence.substack.com/p/the-sequence-knowledge-issue-916) — The full essay on amortising inference-time reasoning into model weights. (not read: paywall)

## Worth learning next

- Self-consistency (sample-and-vote) and how its cost compares with fine-tuning on its outputs for a fixed task in your own LLM features.
- Rejection-sampling fine-tuning and STaR-style self-training as practical forms of this idea.

## Source

- Issue on the web: https://thesequence.substack.com/p/the-sequence-knowledge-issue-916
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0149670f74ebbd)
