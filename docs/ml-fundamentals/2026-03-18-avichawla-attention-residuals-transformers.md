---
title: "A New Way to Handle Residual Connections in Transformers"
source: "Daily Dose of Data Science"
date: 2026-03-18
topic: ml-fundamentals
tags: [transformers, attention, model-architecture, llm-training, research-papers]
link: "https://blog.dailydoseofds.com/p/a-new-way-to-handle-residual-connections"
gmail_thread: "19cfd9d6d781e831"
---

## Summary

The issue explains Attention Residuals (AttnRes), a change to the residual connection proposed by the Kimi team. In a standard pre-norm Transformer every sub-layer's output is added back with weight 1, so the hidden state at depth L is an equal-weight sum of all earlier layers; its magnitude grows with depth and new layers get drowned out ("PreNorm dilution"). AttnRes lets each layer attend, with softmax and a learned query, over the outputs of earlier layers, the same idea attention applied to the sequence dimension, now applied to depth. A block variant keeps memory and pipeline traffic manageable. The issue opens with a sponsor slot and ends with links to the newsletter's own paid courses.

## Key takeaways

- Plain residuals weight every earlier layer equally, so the residual stream's norm grows roughly linearly with depth and deep layers must emit ever larger outputs to matter, which hurts training stability.
- Full AttnRes gives each layer one learned query vector and an input-dependent softmax over all previous layer outputs, so different tokens can pull from different depths.
- Block AttnRes groups layers into about 8 blocks: plain residual sums inside a block, attention across block summaries, cutting memory from O(L·d) to O(N·d) and avoiding shipping every layer output across pipeline stages.
- The raw token embedding stays available as its own source, so any layer can reach back to the original input; layers can also attend to the partial sum of their current block.
- Reported results: Block AttnRes matches a baseline trained with 1.25x more compute, adds under 2% inference latency, and on a 48B-total / 3B-active Kimi Linear model trained on 1.4T tokens improved GPQA-Diamond by 7.5, Math by 3.6, HumanEval by 3.1 and MMLU by 1.1 points.

## Links

- [Attention Residuals (arXiv 2603.15031)](https://arxiv.org/abs/2603.15031) — The Kimi Team paper: replaces fixed residual accumulation with softmax attention over earlier layer outputs, introduces the block variant to cut memory and communication, and shows scaling-law gains plus better downstream scores on Kimi Linear pre-trained on 1.4T tokens, with reduced PreNorm dilution.

## Worth learning next

- Revisit pre-norm vs post-norm Transformers and why residual stream growth matters for deep models.
- Read how pipeline parallelism moves activations between stages, to see why Block AttnRes exists.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/a-new-way-to-handle-residual-connections
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19cfd9d6d781e831)
