---
title: "The Anatomy of Diffusion LLMs"
source: "Daily Dose of Data Science"
date: 2026-04-13
topic: ml-fundamentals
tags: [diffusion-llm, diffusion-models, llm-inference, memory-bandwidth, gpu]
link: "https://blog.dailydoseofds.com/p/the-anatomy-of-diffusion-llms"
gmail_thread: "19d8387c4ff1c2d5"
---

## Summary

A short issue that points to Part 1 of a deep dive on diffusion language models. It contrasts today's autoregressive LLMs, which emit one token at a time and reload all weights for every token, with diffusion LLMs, which start from a fully masked sequence and unmask all positions in parallel over several refinement steps with bidirectional attention. The deep dive builds the idea from first principles: why autoregressive decoding is memory-bandwidth bound, why Gaussian noise does not suit discrete tokens, how masked diffusion trains on an ELBO-derived objective, unmasking strategies, and block diffusion for KV-cache compatibility. It also quotes early results showing the approach is catching up.

## Key takeaways

- Autoregressive decoding runs at roughly 1 FLOP per byte moved while an A100 is built for 100+; for a 7B FP16 model, reading the ~14 GB of weights takes about 7 ms per token versus about 0.1 ms of maths, so decoding is limited by memory bandwidth, not compute.
- Diffusion LLMs unmask many tokens per step, which turns inference into a compute-bound workload that suits GPUs better.
- Continuous Gaussian noise does not work on discrete tokens; masked (absorbing-state) diffusion replaces noise with a mask token and trains with an ELBO-derived loss.
- Block diffusion (BD3-LM) generates block by block, keeping KV caching possible, and comes within 0.5 perplexity of autoregressive models on LM1B.
- LLaDA 8B matches LLaMA 3 on MMLU and beats it on TruthfulQA and HumanEval; Dream 7B is already served in production with SGLang.
- Bidirectional attention may also ease the "reversal curse" (GPT-4 scored 79% forward vs 33% reversed on celebrity-parent facts in the cited study).

## Links

- [Diffusion LLMs, Part 1](https://www.dailydoseofds.com/diffusion-models-part-1/) — Explains the autoregressive bottleneck with concrete numbers (7B FP16 model on an A100: ~7 ms weight reads vs ~0.1 ms compute per token), the reversal curse, and the basics of image diffusion's forward noising process before moving to masked diffusion for text; the masked-diffusion maths and the rest are for paying members (not read: paywall, beyond the opening sections).

## Packages and tools

- [SGLang](https://github.com/sgl-project/sglang) — LLM serving framework, mentioned as already serving the Dream 7B diffusion model in production · area: ai-llm

## Worth learning next

- Arithmetic intensity and the roofline model, to reason about why LLM decoding is memory-bound and how batching changes that.
- KV caching and speculative decoding as the autoregressive answers to the same bottleneck.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/the-anatomy-of-diffusion-llms
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19d8387c4ff1c2d5)
