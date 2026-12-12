---
title: "Weekly Dose #23 - Gemini Opens Up, Meta Opens Its Weights, and NVIDIA Thinks in Loops"
source: "Machine Learning Pills"
date: 2026-10-17
topic: ai-engineering
tags: [model-selection, open-models, looped-models, evals, distillation]
link: "https://mlpills.substack.com/p/weekly-dose-23-gemini-opens-up-meta"
gmail_thread: "1a149364d82ff2ca"
---

## Summary

A builder-focused roundup of five AI stories from 11 to 17 October 2026. Gemini 4 Argon became generally available through the API, Meta released open weights for Muse Spark Open (816B total, 42B active parameters, 1M-token context, restricted commercial licence), and NVIDIA's Dory 4B uses a looped architecture whose per-token compute can be dialled up. Anthropic described its anti-distillation measures, including restrictions on moving reasoning state between accounts and models. A research paper argued that LLM evaluation is a forecasting problem, since recent evaluations predict future performance better than old ones.

## Key takeaways

- Gemini 4 Argon's introductory API price is $2 per million input tokens and $10 per million output tokens, with a 95% discount on cached input.
- Open weights shift cost to the operator: serving infrastructure, licence review and maintenance. Benchmark the hosted version on your own tasks before planning self-hosting.
- Looped (latent-recurrent) models reuse a shared block of layers several times per token; Dory scored 50.3% on SWE-bench Verified with one loop and 61.8% with four, so parameter count alone no longer describes inference cost.
- Anthropic reports its distillation defences cut harvested data by about 90 to 99%; reasoning transcripts can be organization-bound, which matters if you replay stored conversations or switch models mid-workflow.
- Keep a recent, time-sliced evaluation set next to your fixed regression set, and compare model rankings across periods.
- Model selection should be a maintained process that tracks task success, latency and total cost together.

## Links

- [Sundar Pichai on Gemini 4 Argon availability](https://x.com/sundarpichai/status/2110038898009407584) — Embedded post announcing that Gemini 4 Argon is generally available through the API and AI Studio, at an introductory $2/$10 per million input/output tokens with a 95% cached-input discount. (not read: failed)
- [AI at Meta on Muse Spark Open](https://x.com/AIatMeta/status/2110779754274292212) — Embedded post on the release of Muse Spark Open's weights (816B total, 42B active, 1M context) under a licence with limited commercial terms. (not read: failed)
- [NVIDIA-Nemotron-Labs-Dory1.0-4B-BF16](https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory1.0-4B-BF16) — Model card for NVIDIA's 4B looped (latent-recurrent) model, which reuses a shared block of layers, mixes sliding-window and full attention, supports up to 256K tokens, and improves on most benchmarks from one to four loops (SWE-bench Verified 50.3 to 61.8) while trailing some larger models.
- [Anthropic on distillation defences](https://x.com/AnthropicAI/status/2109795898909950247) — Embedded post pointing to Anthropic's report on its anti-distillation measures, which it says cut harvested data by roughly 90-99% and include limits on moving reasoning state between conversations, models and accounts. (not read: failed)
- [Micah Goldblum on "LLM Evaluation is a Forecasting Problem"](https://x.com/micahgoldblum/status/2110429749889704356) — Embedded post by one of the authors introducing the paper showing that recent evaluations predict future model performance better than older ones, with code and data released. (not read: failed)

## Packages and tools

- [vLLM](https://github.com/vllm-project/vllm) — LLM serving engine listed as supporting Muse Spark Open's weights. · area: ai-llm
- [SGLang](https://github.com/sgl-project/sglang) — LLM serving framework also listed as supporting Muse Spark Open. · area: ai-llm
- [MLX](https://github.com/ml-explore/mlx) — Apple's array framework for machine learning on Apple silicon; supports Muse Spark Open, which Meta demoed on two Mac Studios. · area: ai-llm

## Worth learning next

- Building a time-sliced eval set from production traffic for model selection
- How thinking/reasoning blocks must be preserved when replaying conversations through the Claude API

## Source

- Issue on the web: https://mlpills.substack.com/p/weekly-dose-23-gemini-opens-up-meta
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a149364d82ff2ca)
