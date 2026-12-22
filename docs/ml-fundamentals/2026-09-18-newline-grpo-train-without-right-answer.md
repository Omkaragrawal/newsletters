---
title: "Members-only: We trained a model without giving it the right answer. Open for 24 hours"
source: "newline (fullstack.io)"
date: 2026-09-18
topic: ml-fundamentals
tags: [grpo, fine-tuning, reinforcement-learning, llm-training]
link: ""
gmail_thread: "1a0b150eb81c0fde"
---

## Summary

A short write-up of an AI Engineering Lab session (mostly promoting a time-limited recording and the paid membership) on GRPO fine-tuning. Unlike supervised fine-tuning, GRPO has the model generate several answers per prompt, score them against each other and reinforce the above-average ones, which suits tasks with no single correct answer. The team built and validated a scoring classifier first, then trained for 300 steps and checked results on held-out data.

## Key takeaways

- In GRPO no answer key appears: four attempts scored 0.31, 0.68, 0.22 and 0.55 against a group average of 0.44 means the second and fourth get reinforced and the others pushed down; one such pass is one step.
- The hard part is a reward you can trust, not the training code: they built a human-versus-model-writing classifier from examples and tested it separately (94% accuracy) before training.
- Validate on data kept fully out of training and check the model is improving rather than gaming the reward; all 30 reviewed held-out examples improved after 300 steps.

## Worth learning next

- Reward hacking: how to detect a model exploiting its scorer
- Building and validating a reward classifier before RL fine-tuning

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0b150eb81c0fde)
