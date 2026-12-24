---
title: "Inside the Chinese AI labs where America's AI controls created its toughest competition"
source: "Exponential View"
date: 2026-05-13
topic: business-strategy
tags: [ai-industry, china, export-controls, compute, open-source-models]
link: "https://www.exponentialview.co/p/inside-chinese-ai-labs-efficiency-moat"
gmail_thread: "19e223eaf8dc1334"
---

## Summary

Azeem Azhar's team spent a week visiting 14 Chinese AI and robotics labs (DeepSeek, Moonshot, MiniMax, Z.ai, ByteDance, Alibaba, Ant Group, Xiaomi, Unitree and others) to see how US chip export controls are biting. They found compute really is scarce: China's AI compute stock runs two to three years behind the US, and the gap in deployable compute widened from about 3x in 2023 to about 8x by early 2026. Yet Chinese open models are only six to eight months behind the US frontier, which the authors explain as an "efficiency moat" forced by the constraint: they estimate Chinese labs get 4-7x more capability per unit of compute than naive scaling would predict. The free part covers the compute gap, pricing and margins; the "how did they do it" analysis is for paid subscribers.

## Key takeaways

- Constraints became capability: with a roughly three-year compute handicap, Chinese labs still trail by only months, which the authors put down to 4-7x better intelligence per unit of compute.
- Chinese compute does double duty, training models and serving huge consumer apps (Doubao alone has about 100M daily users); they estimate ~9 quadrillion tokens a month in China versus ~4 quadrillion for the main Western providers.
- Price gap: DeepSeek V4 Pro charges $0.43 per million input and $0.87 per million output tokens, about 11x and 28x cheaper than Claude Opus 4.6, while Z.ai claims a 50% gross margin and MiniMax about 70% on enterprise.
- Funding gap: China's AI startups raised about $12.4B in 2025 against $285B in the US; compute is further split because many big firms (Ant, Meituan and others) train their own models.
- Hardware gap: Huawei's Ascend 950PR is roughly H100-class and planned at about 750,000 units this year, around a tenth of Nvidia's shipments; smuggled Nvidia chips arrive via Singapore but an order of magnitude below US volumes.
- On the ground: every lab watches ByteDance's Doubao, respects DeepSeek's research process, and rates Claude as the best coding model; researchers are very young (average age 25 at one lab).
- Most of the best local models are Chinese open-source distills (DeepSeek R1 7B has 85M Ollama pulls), and Cursor built Composer 2 on Moonshot's Kimi K2.5.

## Links

- [CAISI evaluation of DeepSeek V4 Pro (NIST)](https://nist.gov/news-events/news/2026/05/caisi-evaluation-deepseek-v4-pro) — The US Center for AI Standards and Innovation's assessment, cited for putting Chinese models about eight months behind the US. (not read: fetch limit)
- [Cursor admits its new coding model was built on top of Moonshot AI's Kimi](https://tech.yahoo.com/ai/copilot/articles/cursor-admits-coding-model-built-184109599.html) — Report that Cursor's Composer 2 is built on Kimi K2.5. (not read: fetch limit)
- The issue's other sources (compute deals by Anthropic and OpenAI, chip smuggling reports, Nvidia and Huawei shipment estimates, Malaysia and Singapore data centres, Doubao usage, pricing and margin disclosures, DeepSeek's first outside funding) are tracking redirects in the email and could not be resolved. (not read: fetch limit)

## Packages and tools

- [Ollama](https://github.com/ollama/ollama) — Runs open models locally; DeepSeek R1's 7B distill is its second most-pulled model. · area: ai-llm
- [Qwen3](https://github.com/QwenLM/Qwen3) — Alibaba's open model family; the 5GB Qwen3-8B runs on a laptop. · area: ai-llm

## Worth exploring next

- How training efficiency techniques (mixture of experts, distillation, low-precision training) let smaller compute budgets reach frontier-level models.
- Cost-per-token comparisons between open Chinese models and US APIs for backend workloads.

## Source

- Issue on the web: https://www.exponentialview.co/p/inside-chinese-ai-labs-efficiency-moat
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19e223eaf8dc1334)
