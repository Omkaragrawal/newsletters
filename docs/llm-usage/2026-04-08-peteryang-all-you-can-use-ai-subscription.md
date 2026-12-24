---
title: "The All-You-Can-Use AI Subscription Won't Last Forever"
source: "Peter Yang (Behind the Craft)"
date: 2026-04-08
topic: llm-usage
tags: [ai-cost, openclaw, local-llms, ollama, open-models]
link: "https://creatoreconomy.so/p/the-all-you-can-use-ai-subscription"
gmail_thread: "19d6d36f14fe48de"
---

## Summary

Prompted by Anthropic stopping Claude subscriptions from working with OpenClaw, the author argues that flat $200/month "unlimited" AI plans are a subsidy that won't survive always-on agents or the labs' IPOs. He gives ways to keep an agent running cheaply (cheaper API models, a ChatGPT subscription, or a local model through Ollama), shares his `soul.md` persona file, and reports from Shanghai on Chinese open models. The email cuts off at the paywall partway through the China section.

## Key takeaways

- A 24/7 agent burns an order of magnitude more tokens than chat, so flat-rate plans priced for chatbots don't hold; expect tighter limits or $500+ tiers, much as ride prices nearly doubled after Uber and Lyft went public.
- Cheapest fallbacks for an agent: pay-per-use Sonnet ($3 in / $15 out per 1M tokens, vs Opus at $5 / $25), reuse an existing ChatGPT subscription, or run an open model locally.
- Local setup: install Ollama and `ollama run qwen3.5:9b`, which fits Macs with 16 GB RAM; the whole model must fit in RAM or it slows sharply, so match model size to the machine.
- Output price gap per 1M tokens: DeepSeek V3.2 $0.42, MiniMax M2.7 $1.20, Kimi K2.5 $3.00, versus about $15 for GPT-5.4 and Sonnet 4.6 and $25 for Opus 4.6 (10-20x); Chinese open models are said to trail the US frontier by about six months.
- China's open-model strategy: give away base weights so foreign companies post-train on them, then earn money from cloud inference.
- A persona file that bans filler phrases and asks for direct opinions makes agent output read far less like a chatbot.

## Links

- The links (the author's OpenClaw beginner tutorial, the Ollama download page, the Qwen 3.5 model page) were tracking redirects only and could not be resolved. (not read: fetch limit)

## Packages and tools

- [OpenClaw](https://github.com/openclaw/openclaw) — Open-source personal agent; Claude subscriptions no longer work with it · area: ai-llm
- [Ollama](https://ollama.com/) — Runs open models locally on a laptop with data kept on the machine · area: ai-llm
- [Qwen](https://github.com/QwenLM) — Alibaba's open-weight model family; the 9B Qwen 3.5 is suggested for 16 GB Macs · area: ai-llm

## Worth learning next

- Estimate token spend for an always-on agent and compare API, subscription and local costs.
- Running open models behind an OpenAI-compatible endpoint for a Node.js service.

## Source

- Issue on the web: https://creatoreconomy.so/p/the-all-you-can-use-ai-subscription
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19d6d36f14fe48de)
