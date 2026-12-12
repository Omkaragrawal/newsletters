---
title: "When Are Diffusion Language Models Actually Faster Than Autoregressive Decoding?"
source: "LLMs Research"
date: 2026-11-30
topic: ml-fundamentals
tags: [inference, diffusion-models, speculative-decoding, gpu, throughput]
link: "https://llmsresearch.substack.com/p/when-are-diffusion-language-models"
gmail_thread: "1a22c8f73ba7be36"
---

## Summary

Diffusion language models commit many tokens per forward pass, and headline numbers (e.g. about 1,450 tok/s for DiffusionGemma) look far ahead of autoregressive decoding. The issue shows those wins are measured at batch size 1, often against weak baselines, and uses a roofline model to show diffusion, like speculative decoding, only spends GPU compute that is idle at small batch. The advantage shrinks or disappears on a busy server and varies threefold by task.

## Key takeaways

- Batch-1 autoregressive decoding is memory-bandwidth bound; diffusion and speculative decoding both exploit the idle compute, and both lose that edge as batch size grows.
- Google's own report shows plain autoregressive Gemma 4 regaining the throughput lead at about 32 concurrent requests; its speculative baseline committed only 1.40 tokens/pass (good speculators manage 3-6). Quality also trails (69.1 vs 84.2 on AIME 2026).
- Tokens per pass depend heavily on the task: about 28.8 on grammar correction vs 8.7 on story writing for DiffusionGemma. Copy/edit-heavy output is cheap; novel text is expensive.
- Against a strong speculator (DFlash 2), Clover-35B wins modestly on agent replay and chat but loses on MATH-500.
- Roofline rule for a dense model on an H100 (ridge about 295 FLOPs/byte): diffusion beats batched autoregressive decoding only while batch < 295 x tau / L (tau = tokens committed per pass, L = block length); for MoE multiply by roughly total/active parameters.
- The cleanest results use diffusion to draft and an autoregressive pass to verify.

## Links

- [When Are Diffusion Language Models Actually Faster Than Autoregressive Decoding?](https://llmsresearch.substack.com/p/when-are-diffusion-language-models) — The article itself, which has no outbound links: it checks headline diffusion-LM speeds (DiffusionGemma, Clover-35B, Lafa, DiffResearch) against batch size, baseline strength and task, and derives a roofline rule for when batched autoregressive decoding catches up.

## Packages and tools

- [Hugging Face Transformers](https://github.com/huggingface/transformers) — Model library whose plain greedy generation served as the slow autoregressive baseline in the Lafa and DiffResearch speed claims. · area: ai-llm

## Worth learning next

- Roofline analysis and why LLM decode is memory-bound; how continuous batching in vLLM/TGI changes the economics.
- Speculative decoding and multi-token prediction as options when self-hosting models.

## Source

- Issue on the web: https://llmsresearch.substack.com/p/when-are-diffusion-language-models
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a22c8f73ba7be36)
