---
title: "Advanced NLP Interview #4 - The Two-Slot Swap"
source: "AI Interview Prep"
date: 2026-10-18
topic: ml-fundamentals
tags: [transformers, diffusion-llm, interview-prep, model-architecture]
link: "https://aiinterviewprep.substack.com/p/advanced-nlp-interview-4-the-two"
gmail_thread: "1a14f2c0af66bfe2"
---

## Summary

An interview question built on the request to "replace the transformer with diffusion". The issue separates three independent choices in any model: the architecture (the parameterised function mapping input to scores), learning (how weights are set) and inference (how scores become outputs). "Transformer" names the first; autoregressive, diffusion and flow-based are modelling paradigms that cover the second and third. Treating them as interchangeable leads to bad ablations, mis-scoped projects and misdirected debugging.

## Key takeaways

- Architecture = the form of the parameterisation; weights = the parameters it holds; paradigm = the probability model built on the scores and how you generate from it.
- A transformer can carry more than one paradigm: both autoregressive and diffusion language models run on transformers.
- Conflating the two in an ablation means changing two things while reporting one.
- "Swap to diffusion" is not a component swap: it changes the training objective, the generation procedure and evaluation, while still needing an architecture underneath.
- Changing the decision rule alone (argmax vs sampling) changes outputs with architecture and weights untouched, so a "regression" may live in inference, not the model.

## Links

- [Attention Is All You Need](https://arxiv.org/abs/1706.03762) — The 2017 paper that introduced the Transformer, a sequence transduction network built only on attention with no recurrence or convolution. It reports better translation quality than earlier models while training faster and parallelising better; the post cites it to show the Transformer was framed as an architecture, not a modelling paradigm.

## Worth learning next

- How diffusion language models generate text compared with autoregressive decoding
- Decoding strategies (greedy, beam, top-p sampling) and their effect on output quality

## Source

- Issue on the web: https://aiinterviewprep.substack.com/p/advanced-nlp-interview-4-the-two
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a14f2c0af66bfe2)
