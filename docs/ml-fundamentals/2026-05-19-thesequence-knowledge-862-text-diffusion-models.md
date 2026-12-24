---
title: "The Sequence Knowledge #862: Learning About Text Diffusion Models"
source: "TheSequence"
date: 2026-05-19
topic: ml-fundamentals
tags: [diffusion-models, llm-architecture, autoregressive-models, transformers]
link: "https://thesequence.substack.com/p/the-sequence-knowledge-862-learning"
gmail_thread: "19e3ff09a0aadb4e"
---

## Summary

Opens a series on text diffusion models, pitched as one of the most credible alternatives to autoregressive transformers for language. Images and video are dominated by diffusion (start from noise, denoise step by step), while LLMs such as GPT-4, Claude and Llama generate strictly left to right, one token at a time. Free preview only: the email gives the motivation, the weaknesses of autoregression, and then cuts off.

## Key takeaways

- Autoregressive LLMs commit each token permanently, so an early mistake stays in the context and can cascade ("generation drift"); they cannot easily plan the whole output first.
- The "reversal curse": a model that can recite a sequence forward often fails at it backward, because causal attention only learned one direction.
- Diffusion for text instead refines a whole sequence over several denoising steps, which in principle allows global planning, revision of earlier parts and parallel generation.

## Links

- [The Sequence Knowledge #862](https://thesequence.substack.com/p/the-sequence-knowledge-862-learning) — The full post on how text diffusion models work and where they stand against autoregressive LLMs (not read: paywall, free preview only).

## Worth learning next

- Masked (discrete) diffusion for text and how it differs from continuous image diffusion.
- Where diffusion LLMs might win in practice: latency through parallel decoding, infilling and code editing.

## Source

- Issue on the web: https://thesequence.substack.com/p/the-sequence-knowledge-862-learning
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19e3ff09a0aadb4e)
