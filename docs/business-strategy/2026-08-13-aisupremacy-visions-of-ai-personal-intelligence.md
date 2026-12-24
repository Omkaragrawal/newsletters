---
title: "Visions of AI: Personal Intelligence"
source: "AI Supremacy"
date: 2026-08-13
topic: business-strategy
tags: [startups, open-weight-models, fine-tuning, ai-funding, data-sovereignty]
link: "https://www.ai-supremacy.com/p/visions-of-ai-personal-intelligence"
gmail_thread: "19ff870884e502d7"
---

## Summary

The first of a new AI Supremacy format: short profiles of AI startups. This one covers River AI, founded by xAI co-founder Igor Babuschkin, which raised about $1.1 billion in a seed/Series A round led by General Catalyst and AMP PBC, with Nvidia, AMD Ventures, Y Combinator and Temasek joining. River pitches personal, user-owned AI built on open-weight models and sells an API that lets companies run reinforcement learning and LoRA fine-tuning on open models without managing infrastructure. The author frames it as part of the late-2026 sovereign-AI and open-source theme, closer in spirit to Thinking Machines Lab than to a "US Mistral".

## Key takeaways

- River's bet: enterprises will move from off-the-shelf frontier-lab models to privately owned open-weight models tuned to their own data, so the money is in making RL and LoRA fine-tuning easy.
- The product claims RL runs finish in 15 to 20 minutes, with the platform handling weight transfers, sampling-training consistency and elastic compute; it is billed per million tokens and supports models from about 35 billion to 1 trillion parameters.
- The investor case (General Catalyst's Hemant Taneja) is that open models are the counterweight to AI concentrating in one or two providers, and that the US needs its own open models while China leads in open weights.
- A billion-dollar first round puts River in a small club with SSI, World Labs and AMI; the author notes the valuation and how personal the "personal AI" will be are still unclear.
- LoRA, from a 2021 Microsoft paper, is what makes cheap customisation of huge models practical: tiny adapter files instead of full fine-tunes.

## Links

- [River AI](https://river.ai/) — River's site describes one API for training, RL and inference that runs on River Cloud or on a customer's own GPUs, fine-tunes open-weight families such as Qwen, Kimi, GLM, DeepSeek and Nemotron, and serves checkpoints behind an OpenAI-compatible endpoint, priced per token.
- [General Catalyst interview with Igor Babuschkin](https://x.com/generalcatalyst/status/2087151352095076508) — Video interview with Hemant Taneja covering co-founding xAI, owning your AI, betting on open weights, making money on free models, continual learning, an API that updates weights and a 20-minute training run. (not read: failed)
- [Hemant Taneja](https://www.linkedin.com/in/hemanttaneja/) — Profile of General Catalyst's CEO, the lead investor quoted on open models as a counter to concentration. (not read: failed)
- [LoRA: Low-Rank Adaptation of Large Language Models](https://arxiv.org/abs/2106.09685) — Freezes pretrained weights and trains small low-rank matrices in each Transformer layer; on GPT-3 175B it cuts trainable parameters about 10,000x and GPU memory about 3x versus full fine-tuning.

## Packages and tools

- [River API](https://river.ai/) — Hosted RL and LoRA fine-tuning and inference for open-weight models · area: ai-llm

## Worth exploring next

- How LoRA and QLoRA fine-tuning work, and when fine-tuning beats RAG for a company's own data.
- The economics of open-weight model platforms versus frontier-model APIs for enterprises.

## Source

- Issue on the web: https://www.ai-supremacy.com/p/visions-of-ai-personal-intelligence
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19ff870884e502d7)
