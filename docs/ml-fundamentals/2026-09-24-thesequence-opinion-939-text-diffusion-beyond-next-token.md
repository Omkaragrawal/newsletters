---
title: "The Sequence Opinion - Issue 939: Beyond the Next Token"
source: "TheSequence"
date: 2026-09-24
topic: ml-fundamentals
tags: [diffusion-models, llm, text-generation, transformers]
link: "https://thesequence.substack.com/p/the-sequence-opinion-issue-939-beyond"
gmail_thread: "1a0d324dc3a0fe81"
---

## Summary

An opinion piece on text diffusion models as an alternative to autoregressive next-token generation. Free preview only: the email covers the opening framing; the analysis of how language emerges from denoising and the trade-offs is behind the paywall.

## Key takeaways

- Diffusion is not the opposite of a transformer: the transformer is the network, while autoregression and diffusion are two ways to train and generate with it (LLaDA, for example, is a transformer-based text diffusion model).
- Autoregressive generation is append-only: once a token is emitted, later tokens must live with it.
- Text diffusion starts from a corrupted or masked sequence and denoises it over several steps, filling many positions in parallel, which promises faster generation and easier editing.
- The open problem is keeping those parallel choices consistent without spending the speed gain on extra compute.

## Links

- [The Sequence Opinion 939: Beyond the Next Token](https://thesequence.substack.com/p/the-sequence-opinion-issue-939-beyond) — Full essay, paid (not read: from issue text).

## Packages and tools

None named.

## Worth learning next

- Read the LLaDA paper to see how masked diffusion is trained for text.

## Source

- Issue on the web: https://thesequence.substack.com/p/the-sequence-opinion-issue-939-beyond
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0d324dc3a0fe81)
