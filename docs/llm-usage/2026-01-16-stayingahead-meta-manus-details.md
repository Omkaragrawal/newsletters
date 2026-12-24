---
title: "meta manus details"
source: "Staying Ahead (Vaibhav Sisinty)"
date: 2026-01-16
topic: llm-usage
tags: [ai-agents, computer-use, ai-news, ai-workflow]
link: "https://www.stayingahead.com/p/meta-manus-details"
gmail_thread: "19bc6dbf433a0edf"
---

## Summary

A hands-on look at Manus, the autonomous agent Meta bought for about $2 billion in a deal closed in 10 days. The author tests it on three everyday jobs (competitor research to a table, turning that research into a 3-slide deck, and bulk research on 12 SaaS tools into a spreadsheet) and reports time, credit use and failure modes. Short news items cover ChatGPT Health, Gemini Personal Intelligence and Google's TranslateGemma, plus three new AI tools.

## Key takeaways

- Manus differs from chat assistants by doing the work end to end: it runs on Claude with 29 integrated tools, gives each task a sandboxed Linux environment, splits work across multiple agents, and topped the GAIA benchmark.
- Measured runs: competitor table in about 5 minutes (~130 credits), 3-slide deck matching an uploaded template in about 3 minutes (~95 credits), 12-tool spreadsheet in about 2 minutes (~62 credits).
- Limits to plan for: about 6% of 50 tasks had errors (one price was a month stale, so verify time-sensitive facts), credit use is unpredictable (60-credit tasks grew to 200, so budget 2x), nothing behind a login works, and tasks take 2-10 minutes.
- The author's read on the deal: Meta bought operational knowledge from about 80 million real tasks (what outputs people want, which tools to wire in, when to stop) rather than spend a year discovering it.

## Links

### News

- [Introducing ChatGPT Health](https://openai.com/index/introducing-chatgpt-health/) — A separate ChatGPT space that connects medical records and wellness apps with isolated storage and memory, kept out of training; built with 260+ physicians and launched through a waitlist, records US-only.
- [Gemini Personal Intelligence](https://blog.google/innovation-and-ai/products/gemini-app/personal-intelligence/) — US beta that lets Gemini use Gmail, Photos, YouTube and Search history for answers; off by default, per-app opt-in, for AI Pro and Ultra personal accounts.
- [TranslateGemma](https://blog.google/innovation-and-ai/technology/developers-tools/translategemma/) — Open translation models built from Gemma 3 in 4B, 12B and 27B sizes covering 55 languages; the 12B beats the 27B Gemma 3 baseline on WMT24++.

### Tools

- [Manus Meeting Minutes](https://manus.im/blog/manus-meeting-minutes) — One-tap recording of in-person meetings that produces speaker-attributed summaries, key points and to-dos you can turn into slides or sites.
- [Pane](https://paneapp.com) — Spreadsheet with a built-in agent that writes formulas, edits cells and builds charts from plain-language requests; imports CSV, Excel and PDF.
- [Unloop](https://www.unloop.so) — iPhone self-reflection app that maps recurring behaviour patterns as a visual loop with an AI character.
- [Manus](https://manus.im/) — Task-running agent for slides, sites, research and workflows, with web, mobile, desktop and API access.

## Packages and tools

- [Manus](https://manus.im/) — Autonomous multi-agent task runner built on Claude with sandboxed environments · area: ai-llm
- [TranslateGemma](https://blog.google/innovation-and-ai/technology/developers-tools/translategemma/) — Open Gemma 3-based translation models (4B/12B/27B, 55 languages) · area: ai-llm
- [Pane](https://paneapp.com) — AI spreadsheet agent · area: ai-llm

## Worth learning next

- GAIA and similar agent benchmarks, and how to set a credit or token budget with a hard stop for long-running agent tasks.
- Sandboxing agents (per-task VMs or containers, network proxies) when building your own task runner.

## Source

- Issue on the web: https://www.stayingahead.com/p/meta-manus-details
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19bc6dbf433a0edf)
