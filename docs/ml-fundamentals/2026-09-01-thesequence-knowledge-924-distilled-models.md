---
title: "The Sequence Knowledge - Issue 924: The Distilled Models You Need to Know About"
source: "TheSequence"
date: 2026-09-01
topic: ml-fundamentals
tags: [distillation, quantization, open-models, local-llms]
link: "https://thesequence.substack.com/p/the-sequence-knowledge-issue-924"
gmail_thread: "1a05cbbd4448c224"
---

## Summary

A survey of distilled models, from DistilBERT and Gemini Flash to Gemma, Llama, Qwen, DeepSeek, Phi, Ministral and PrismML's Bonsai 27B. Free preview only: the email stops after the opening, which uses Bonsai 27B (a 27B model shipped at about 5.9 GB ternary and 3.9 GB binary, derived from Qwen3.6-27B) to argue that distillation, pruning, quantization-aware training and systems work are merging into one pipeline.

## Key takeaways

- A 27B model in 16-bit needs about 54 GB for weights; low-bit training can bring the same model family to 4 to 6 GB, small enough for a high-end phone while keeping much of its reasoning and tool use.
- Bonsai is not classic teacher-student distillation; it relies on end-to-end low-bit training and quantization, which shows how blurred the line between distillation and compression has become.
- Think in model lineages, not single checkpoints: a frontier model finds a capability, smaller models learn its output distribution or reasoning traces, pruned and low-bit descendants package it for devices.

## Links

- [The Sequence Knowledge #924](https://thesequence.substack.com/p/the-sequence-knowledge-issue-924) — The full essay on what counts as distillation and the main distilled model families (not read: paywall, free preview only).

## Worth learning next

- Logit (soft-label) distillation versus training on a teacher's reasoning traces, and when each is used.
- How ternary and binary weights are trained and what inference kernels they need.

## Source

- Issue on the web: https://thesequence.substack.com/p/the-sequence-knowledge-issue-924
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a05cbbd4448c224)
