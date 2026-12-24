---
title: "Baking a Model"
source: "Software Design: Tidy First?"
date: 2026-08-14
topic: ml-fundamentals
tags: [pre-training, post-training, llm-training, mental-models]
link: "https://newsletter.kentbeck.com/p/baking-a-model"
gmail_thread: "1a0007f724b41e46"
---

## Summary

Kent Beck starts a series on how AI models get built, from the point of view of a programmer who is still learning the mechanism. He separates the product into a conventionally programmed user interface and the model proper, which is "a bag of numbers" produced by training rather than written statement by statement. Using a baking analogy, pre-training is cold proofing: one huge, expensive batch you set up and then cannot touch, whose output is not usable on its own. Post-training is the shaping and cooking: many small, iterative experiments by model engineers whose surviving code and data are layered onto the raw model. A follow-up on the teams and roles involved is promised. A closing advert for his advisory work is left out.

## Key takeaways

- Training is programming by a different route: you still change an artifact to change its future behaviour, but you set initial conditions and data instead of writing the steps.
- Pre-training is a single big bet (hundreds of millions of dollars and, more costly, months of delay) with checkpoints for crashes and monitoring for runs that drift and need a restart.
- Post-training is many small batches: engineers target specific weaknesses of the raw model, try tweaks, and keep the experiments that survive as supplements applied to the current model.
- The model alone is not the product: it needs a UI layer (formatting, sequencing, authentication) plus a user and compute to answer a request.
- Training vocabulary is still loose: "training" in practice means pre-, mid- and post-training composed together.

## Worth learning next

- What mid-training is and where it sits between pre-training and post-training.
- Post-training methods (SFT, RLHF, DPO) at the level an application engineer needs to judge model behaviour.

## Source

- Issue on the web: https://newsletter.kentbeck.com/p/baking-a-model
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0007f724b41e46)
