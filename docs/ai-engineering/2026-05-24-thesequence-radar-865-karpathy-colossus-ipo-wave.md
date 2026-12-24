---
title: "The Sequence Radar #865: Last Week in AI: Karpathy, Google, Colossus, and the Coming IPO Wave"
source: "TheSequence"
date: 2026-05-24
topic: ai-engineering
tags: [ai-news, ai-industry, ai-research, diffusion-llm, ai-infrastructure]
link: "https://thesequence.substack.com/p/the-sequence-radar-865-last-week"
gmail_thread: "19e59a7f6b1f1449"
---

## Summary

TheSequence's weekly radar argues the frontier has become a capital-structure story. Google framed I/O as the "agentic Gemini era" (Gemini Omni, Gemini 3.5 Flash, the Antigravity agent platform and TPU 8i). Andrej Karpathy joined Anthropic to build a team using Claude to speed up pretraining research. Anthropic leased xAI's Colossus 1 (over 300 MW, about 220,000 GPUs) for roughly 1.25 billion dollars a month through May 2029, and Cerebras's IPO closed day one near a 95 billion dollar market cap ahead of planned SpaceX, OpenAI and Anthropic listings. Research picks cover HRM-Text, AI peer reviewers, NVIDIA's tri-mode Nemotron diffusion model, StitchVM and Spreadsheet-RL, plus funding and M&A news including Anthropic buying Stainless.

## Key takeaways

- The editor's thesis: frontier moats are shifting from "best loss curve" to who can fund multi-year compute leases, hire the people who use that compute efficiently and keep a public-market story coherent.
- Compute is now a tradeable, long-dated supply contract, even between competitors (Anthropic leasing from xAI); Cerebras's S-1 shows a 24.6 billion dollar backlog and more than 20 billion dollars of OpenAI inference capacity, but about 86% of 2025 revenue came from two UAE-linked customers.
- HRM-Text claims competitive benchmarks with up to 900x fewer training tokens by replacing transformers with a dual-timescale hierarchical recurrent model trained only on instruction-response pairs.
- Nemotron-Labs-Diffusion unifies autoregressive, diffusion and self-speculation decoding in one model: diffusion drafts and AR verifies, raising throughput without multi-token prediction heads.
- In a CMU study grading 2,960 AI-written criticisms of 82 Nature-family papers, AI reviewers surfaced significant critiques but lacked subfield context and overlapped heavily, so they are best used to augment human review.
- Anthropic acquiring Stainless (the SDK generator behind official Anthropic, OpenAI, Google and Cloudflare SDKs) and winding down its hosted products shows developer tooling becoming a competitive lever.

## Links

### AI research

- [HRM-Text: Efficient Pretraining Beyond Scaling](https://arxiv.org/abs/2605.20613) — Sapient Intelligence and MIT's hierarchical recurrent alternative to transformers trained on instruction-response pairs with far fewer tokens. (not read: fetch limit)
- [Nemotron-Labs-Diffusion: a tri-mode language model](https://arxiv.org/abs/2607.05722) — NVIDIA's single model trained jointly for autoregressive, diffusion and self-speculative decoding. (not read: fetch limit)
- [Spreadsheet-RL](https://arxiv.org/abs/2605.22642) — UIUC and Meta's on-policy RL framework and tool harness for training open models on realistic multi-step Excel tasks. (not read: fetch limit)

### AI news

- [Anthropic acquires Stainless](https://www.anthropic.com/news/anthropic-acquires-stainless) — Anthropic's announcement of buying the SDK-generation company behind its official SDKs. (not read: fetch limit)

## Packages and tools

- [Stainless](https://www.stainless.com/) — SDK generator from API specs, now owned by Anthropic, with hosted products being wound down. · area: build-tooling
- [Google Antigravity](https://antigravity.google/) — Google's agent-first development platform announced alongside Gemini 3.5 Flash. · area: ai-llm
- [Exa](https://exa.ai/) — Agent-optimised web search API; raised a 250 million dollar Series C. · area: ai-llm

## Worth learning next

- Speculative decoding and why diffusion drafting with AR verification speeds up inference
- Generating typed SDKs from OpenAPI specs for your own Node.js APIs (and alternatives now that Stainless's hosted product is closing)

## Source

- Issue on the web: https://thesequence.substack.com/p/the-sequence-radar-865-last-week
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19e59a7f6b1f1449)
