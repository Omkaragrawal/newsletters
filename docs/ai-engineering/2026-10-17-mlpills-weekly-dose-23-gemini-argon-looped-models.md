---
title: "Weekly Dose #23 - Gemini Opens Up, Meta Opens Its Weights, and NVIDIA Thinks in Loops"
source: "Machine Learning Pills"
date: 2026-10-17
topic: ai-engineering
tags: [model-selection, open-models, looped-models, evals, distillation]
link: "https://mlpills.substack.com/p/weekly-dose-23-gemini-opens-up-meta"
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

## Worth learning next

- Building a time-sliced eval set from production traffic for model selection
- How thinking/reasoning blocks must be preserved when replaying conversations through the Claude API
