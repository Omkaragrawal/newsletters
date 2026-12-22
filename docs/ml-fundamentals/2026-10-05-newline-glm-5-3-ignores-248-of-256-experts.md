---
title: "Why GLM 5.3 ignores 248 of its 256 experts"
source: "newline"
date: 2026-10-05
topic: ml-fundamentals
tags: [mixture-of-experts, open-models, inference-cost, llm-architecture]
link: ""
gmail_thread: "1a10d2f17e22d7c4"
---

## Summary

A short explainer on how mixture of experts (MoE) makes the 744-billion-parameter open model GLM 5.3 affordable to run. It is the first of five cost tricks from a newline YouTube deep dive on the model; the other four are only in the video.

## Key takeaways

- In each layer GLM 5.3 splits the feed-forward block into 256 small experts; a tiny router scores all 256 for every token and sends it to the top 8, so the other 248 do not run.
- One extra shared expert runs on every token and holds what all tokens need (grammar, basic reasoning), letting the routed experts specialise.
- About 40B parameters are active per token: you keep a 744B model's knowledge in memory but pay per token for something closer to a 40B dense model. Memory, not compute, becomes the main cost.
- The figures come from the model's config file, and a community pruning effort (256 down to 168 experts) that counted every layer arrived at the same architecture.

## Worth learning next

- Why MoE models still need enough GPU memory for all experts, and how expert offloading works
- Router load balancing and why uneven expert use hurts throughput

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a10d2f17e22d7c4)
