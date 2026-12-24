---
title: "The Sequence Knowledge #866: Three Text Diffusion Models You Need To Know About"
source: "TheSequence"
date: 2026-05-26
topic: ml-fundamentals
tags: [diffusion-models, llm-architecture, inference-speed, ai-research]
link: "https://thesequence.substack.com/p/the-sequence-knowledge-866-three"
gmail_thread: "19e63e96a20601f7"
---

## Summary

An explainer on text diffusion models, an alternative to the usual left-to-right, one-token-at-a-time way LLMs write. Diffusion models start from masked or noisy text and refine the whole sequence over several denoising steps. The issue frames three systems as the phases of this new model class: LLaDA (proof it scales), Mercury (commercial speed) and Gemini Diffusion (a frontier lab taking it seriously). Free preview only: the email and web page stop after the introduction.

## Key takeaways

- Diffusion LMs replace "predict the next token" with "learn to undo a corruption process" (usually masking), so they can update many positions per step instead of committing to one token at a time.
- Because every step sees the whole canvas, they use bidirectional context while generating and can revise earlier tokens, which autoregressive models cannot do once a token is emitted.
- The three landmarks: LLaDA showed diffusion can reach real LLM scale, Mercury (Inception Labs) sells it as a speed advantage, and Gemini Diffusion signals Google DeepMind is investing in it.
- The practical pitch for backend teams is latency: parallel refinement can produce many tokens per forward pass, which matters for code completion and other latency-bound uses.

## Links

- [The Sequence Knowledge #866](https://thesequence.substack.com/p/the-sequence-knowledge-866-three) — The post itself; the rest after the introduction (per-model details and trade-offs) is for paid subscribers (not read: paywall).

## Worth learning next

- How masked diffusion training works and how many denoising steps trade off against output quality.
- When a diffusion model's speed would beat a fast autoregressive model with speculative decoding for an API you serve.

## Source

- Issue on the web: https://thesequence.substack.com/p/the-sequence-knowledge-866-three
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19e63e96a20601f7)
