---
title: "Transformers: The one idea behind every LLM"
source: "newline"
date: 2026-07-30
topic: ml-fundamentals
tags: [transformers, attention, llm-fundamentals, pytorch]
link: ""
gmail_thread: "19fafd99c51d5b20"
---

## Summary

A short newline explainer (it also promotes a free workshop) on attention, the mechanism inside every transformer model such as GPT, Claude, Gemini and Llama. It uses the sentence "The animal didn't cross the street because it was too tired" to show why older left-to-right models lost track of what "it" refers to, and why the fix was not better memory but letting every word look at every other word at once. It then explains Query, Key and Value and the three arithmetic steps of attention.

## Key takeaways

- Attention replaces sequential memory: instead of carrying a running summary left to right, each token looks directly at every other token and weights the ones that matter, so nothing has to be remembered.
- Each token produces a Query (what it is looking for), a Key (the label it shows others) and a Value (the information it hands over), which works like a search box matching a query against labels.
- The computation is three steps: score every Query against every Key, turn the scores into weights that sum to 100% (softmax), and blend the Values in those proportions.
- After the blend, "it" carries a large share of "animal"; stacking this operation about a dozen times (plus the other transformer parts) gives GPT-2.
- An untrained attention layer spreads attention roughly evenly; training is what makes it focus on the right words, which is a good way to see why the same code behaves differently before and after training.

## Links

- The email links only to newline's homepage and a workshop registration page (building attention in about 25 lines of PyTorch on Colab and comparing it with GPT-2); the paper it names is listed below.
- [Attention Is All You Need](https://arxiv.org/abs/1706.03762) — The 2017 paper that introduced the transformer, named in the issue. (not read: fetch limit)

## Packages and tools

- [PyTorch](https://pytorch.org/) — Deep learning framework used in the workshop to build attention from scratch. · area: ai-llm
- [Google Colab](https://colab.research.google.com/) — Free hosted notebooks with GPUs, used for the workshop exercise. · area: ai-llm

## Worth learning next

- Implement scaled dot-product attention yourself, then multi-head attention, and compare outputs with a pretrained GPT-2.
- How attention cost grows with context length and why KV caching matters for serving.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19fafd99c51d5b20)
