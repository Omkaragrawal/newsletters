---
title: "The Sequence Knowledge #920: The Physics of Teaching: Distillation Scaling Laws"
source: "TheSequence"
date: 2026-08-25
topic: ml-fundamentals
tags: [distillation, scaling-laws, llm-training, small-models]
link: "https://thesequence.substack.com/p/the-sequence-knowledge-920-the-physics"
gmail_thread: "1a03883287396757"
---

## Summary

Part of TheSequence's distillation series, this essay introduces the Distillation Scaling Laws paper from an Apple team led by Dan Busbridge (early 2025). It frames the paper as doing for knowledge distillation what the Kaplan and Chinchilla laws did for pretraining: turning questions about teacher size, student size and data into curve-fitting instead of folklore. The study is the largest controlled one on distillation so far, with students from 143M to 12.6B parameters, teachers over a similar range and up to 512B training tokens. Free preview only: the email stops just before the section on the shape of the law.

## Key takeaways

- Before this paper, distillation choices ran on anecdotes: a stronger teacher sometimes produced a worse student, and nobody could say in advance whether distilling beat simply training the small model for longer.
- Pretraining already had arithmetic for budgets: Chinchilla's roughly 20 training tokens per parameter came from a fitted loss curve over parameters and tokens.
- The distillation law adds the teacher as a third input: student loss is modelled as a function of student size, distillation tokens and the teacher's own quality, which lets you budget teacher training and distillation together.
- Scale of evidence matters: the fits rest on students from 143M to 12.6B parameters and up to 512B tokens, which is why the issue calls it the closest thing distillation has to physics.

## Links

- [Distillation Scaling Laws (arXiv)](https://arxiv.org/abs/2502.08773) — The Apple paper that fits a scaling law for student loss as a function of student size, distillation data and teacher, and uses it to say when distillation beats supervised training of the small model. (not read: fetch limit)
- [The Sequence Knowledge #920](https://thesequence.substack.com/p/the-sequence-knowledge-920-the-physics) — The full essay on what the fitted curve says and settles (not read: paywall, free preview only).

## Worth learning next

- Chinchilla scaling laws and compute-optimal training, as the baseline the distillation law extends.
- When to distil a small model for an LLM feature versus fine-tuning or prompting a larger hosted one.

## Source

- Issue on the web: https://thesequence.substack.com/p/the-sequence-knowledge-920-the-physics
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a03883287396757)
