---
title: "deepseek again?"
source: "Staying Ahead"
date: 2026-05-05
topic: llm-usage
tags: [deepseek, model-comparison, long-context, open-weights, llm-cost]
link: "https://newsletter.stayingahead.com/p/deepseek-again"
gmail_thread: "19df8384384ff447"
---

## Summary

Vaibhav Sisinty reruns his December DeepSeek tests on the new V4 release. V4 comes as V4-Pro and V4-Flash, jumps from 128K to 1M tokens of context with a redesigned attention architecture, and stays far cheaper than frontier rivals. In a coding test, an equity-split reasoning test and a long-document summary, V4 improved on all three and closed much of the gap with Gemini, though it still trails the frontier.

## Key takeaways

- DeepSeek V4 handles 1M tokens; in a 1M-token setting V4-Pro needs about 27% of the compute and 10% of the memory V3.2 did, making long-document work far cheaper.
- Pricing per million tokens: Flash $0.14 input / $0.28 output; Pro $1.74 input / $3.48 output, roughly 5-10x cheaper than comparable frontier tiers.
- On a "scrape top 10 subreddit posts to CSV" prompt, V4 stopped over-engineering (V3.2 had built an unasked CLI with extra columns) but still used Reddit's JSON endpoint rather than the official API via PRAW.
- On a co-founder equity prompt it built a points-based contribution model with vesting credit, a forfeiture trigger and a separate ESOP reserve, which is usable as a starting document.
- Verdict: still behind Gemini 3.1 and GPT-5.5, but the price-to-performance shift makes it worth testing for long-context and API workloads.

## Links

- [Guide to DeepSeek (December edition)](https://newsletter.stayingahead.com/p/guide-to-deepseek) — The earlier test of DeepSeek V3.2, which found it competent and cheap but beaten by Gemini 3. (not read: fetch limit)
- [Anthropic and OpenAI are both launching joint ventures for enterprise AI services](https://techcrunch.com/2026/05/04/anthropic-and-openai-are-both-launching-joint-ventures-for-enterprise-ai-services/) — News headline on both labs forming joint ventures to sell enterprise AI services. (not read: fetch limit)
- [Pentagon inks deals with Nvidia, Microsoft and AWS to deploy AI on classified networks](https://techcrunch.com/2026/05/01/pentagon-inks-deals-with-nvidia-microsoft-and-aws-to-deploy-ai-on-classified-networks/) — News headline on Pentagon agreements to run AI on classified networks. (not read: fetch limit)
- [Meta buys robotics startup to bolster its humanoid AI ambitions](https://techcrunch.com/2026/05/01/meta-buys-robotics-startup-to-bolster-its-humanoid-ai-ambitions/) — News headline on a Meta robotics acquisition. (not read: fetch limit)

## Packages and tools

- [DeepSeek](https://www.deepseek.com) — Open-weights model family; V4-Pro and V4-Flash with 1M context. · area: ai-llm
- [Picsart AI Playground](https://picsart.com/ai-playground/) — One interface for 146 image, video and audio models from 28 providers with pay-per-generation credits. · area: ai-llm
- [Flowly](https://www.useflowlyapp.com/en) — One-click personal AI assistant on WhatsApp, Telegram or Discord using GPT, Claude or Gemini. · area: ai-llm
- [Postiz](https://postiz.com/) — Open-source social media scheduler for 30+ networks, promptable from Claude, ChatGPT or n8n. · area: utilities
- [PRAW](https://github.com/praw-dev/praw) — Python wrapper for Reddit's official API, the better choice the test expected. · area: http-networking

## Worth learning next

- Benchmark a cheap long-context model against your current one on your own documents before switching; cost per task matters more than per-token price.
- Model routing: send long, low-risk summarisation to a cheap model and keep a frontier model for hard reasoning.

## Source

- Issue on the web: https://newsletter.stayingahead.com/p/deepseek-again
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19df8384384ff447)
