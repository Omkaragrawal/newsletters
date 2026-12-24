---
title: "How the Next Generation of AI Models are Going to Completely Change AI Inference"
source: "Artificial Intelligence Made Simple"
date: 2026-04-29
topic: ai-engineering
tags: [diffusion-models, inference, ai-hardware, kv-cache, inference-time-scaling]
link: "https://www.artificialintelligencemadesimple.com/p/how-the-next-generation-of-ai-models"
gmail_thread: "19dd7c37ec317459"
---

## Summary

Devansh argues that today's AI infrastructure spend is mostly buying memory bandwidth to patch one flaw of autoregressive (AR) LLMs: sequential decoding is memory-bound. Diffusion language models refine a whole block of tokens in parallel, turning decode into compute-bound matrix-matrix work with no KV cache, which suits GPUs whose FLOPs grow far faster than their bandwidth. He walks through why text diffusion is still stuck at 4-16 steps, how cheap scheduling tricks (LogicDiff) lift reasoning, why diffusion makes inference-time search cheap so verifiers become the moat, and which hardware vendors fit a compound denoiser + verifier + VAE pipeline.

## Key takeaways

- AR decode at batch size one has an arithmetic intensity of about 1 FLOP per byte while tensor cores need about 300, so a GPU serving one user runs at under 1% of peak; KV cache, PagedAttention and continuous batching (vLLM) are all patches for this data-movement bottleneck.
- Diffusion LMs flip the bottleneck from memory bandwidth to compute; since FLOPs compound about 3x every two years while bandwidth grows at roughly half that rate, current hardware roadmaps favour diffusion.
- Step count (number of function evaluations) decides diffusion economics: images dropped from 1,000 to about 50 steps by moving from SDEs to ODEs, but discrete text resists distillation (consistency distillation cost LLaDA-8B 6 GSM8K points), leaving text at 4-16 steps.
- Scheduling beats scale: LogicDiff's 4.2M-parameter head that unmasks premises before conclusions took LLaDA-8B from 22.0% to 60.7% on GSM8K with no base-weight changes.
- Branching search is cheap in diffusion because candidates share early coarse steps: cost multiplier = k - (k-1)·s/N, so 4 candidates sharing 40 of 50 steps cost 1.6x, versus 4x for AR branching that clones KV caches.
- If search is cheap, value shifts from the base model to proprietary verifiers and orchestration; GPUs keep the lead for messy multi-model pipelines, while single-purpose ASICs suffer from inter-chip latency during backtracking search.
- MoE diffusion models bring back a memory-bandwidth cost (expert weight loading), and video diffusion is limited by activation memory, which favours high-HBM parts such as AMD's.

## Links

- [Inference-Time Scaling for Diffusion Models beyond Scaling Denoising Steps](https://arxiv.org/abs/2501.09732) — Google paper showing that spending inference compute on searching over noise candidates with verifiers improves diffusion output more than just adding denoising steps. (not read: fetch limit)
- [LogicDiff: Logic-Guided Denoising Improves Zero-Shot Reasoning in Masked Diffusion Language Models](https://arxiv.org/abs/2603.26771) — Paper adding a small classifier that orders unmasking so premises resolve before conclusions, sharply improving GSM8K scores of LLaDA-8B. (not read: fetch limit)

## Worth learning next

- Learn the roofline model and arithmetic intensity to reason about why LLM decode is memory-bound and how batching changes it.
- Study how vLLM's PagedAttention and continuous batching manage KV cache memory, then read about diffusion LMs (LLaDA, Gemini Diffusion) as the contrasting design.
- Look at verifier-guided search (best-of-n, tree search with verifiers) as a design pattern for LLM features where quality matters more than latency.

## Source

- Issue on the web: https://www.artificialintelligencemadesimple.com/p/how-the-next-generation-of-ai-models
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19dd7c37ec317459)
