---
title: "video wars winner"
source: "Staying Ahead"
date: 2026-04-14
topic: ai-engineering
tags: [video-generation, ai-tools, generative-ai, claude-code]
link: "https://www.stayingahead.com/p/seedance-still"
gmail_thread: "19d8c21734b3dfee"
---

## Summary

Vaibhav Sisinty reruns his AI-video comparison two months after calling ByteDance's Seedance 2.0 the best model, this time head-to-head against Kuaishou's Kling 3.0 on four prompts: a dialogue scene with whip pans, an aerial-to-macro battlefield zoom, a match lighting a candle, and a greenhouse shot with exact colours, positions and timings. Seedance wins two and ties two. The issue also carries three AI news items and three tools of the week, one of them a Claude Code plugin for managing skills.

## Key takeaways

- Seedance 2.0 treats a prompt like a shot list: it followed the aerial-to-macro camera move and kept the match-to-candle physics as one coherent take, so it suits narrative and product shots where the camera direction matters.
- Kling 3.0 renders sharper, more textured frames and placed objects precisely in the dense greenhouse prompt, but it sometimes replaces the requested camera move with its own and hard-cuts mid-action, which breaks cause and effect.
- Both models got whip pans right; Seedance scrambled who said which dialogue line while Kling kept the turn order but drifted on lip sync, so multi-speaker dialogue is still a weak spot.
- Specs worth knowing: Seedance does audio and video in one pass, multi-shot sequences and up to 12 reference files (via Higgsfield and fal.ai); Kling does native 4K at 60fps, clips up to 3 minutes, a free tier of about 6 videos a day and a $6.99/month plan.
- Pick by use case: Seedance for directed shots, Kling for high-volume social clips where frame sharpness and price matter more.

## Links

### News

- [Google I/O 2026: what to expect](https://www.androidcentral.com/phones/google-pixel/google-io-2026-what-to-expect) — Android Central's preview of the announcements expected at Google I/O 2026. (not read: fetch limit)
- [Perplexity revenue surges 50% as it shifts from search to autonomous agents](https://techstartups.com/2026/04/08/perplexity-revenue-surges-50-as-ai-startup-shifts-from-search-to-autonomous-ai-agents/) — Report that Perplexity's revenue jumped about 50% as it repositions from AI search towards agents that carry out tasks. (not read: fetch limit)
- [OpenAI has bought AI personal finance startup Hiro](https://techcrunch.com/2026/04/13/openai-has-bought-ai-personal-finance-startup-hiro/) — TechCrunch on OpenAI acquiring Hiro, a startup building an AI personal-finance assistant. (not read: fetch limit)

### Tools of the week

- [Skills Janitor](https://github.com/khendzel/skills-janitor) — Claude Code plugin with nine slash commands and no dependencies that audits installed skills, tracks which ones you invoke, flags duplicates and broken ones, and searches GitHub for new ones. (not read: fetch limit)
- [GhostDesk](https://ghostdesk-iota.vercel.app/) — Windows AI overlay that floats above other apps and is excluded from screen shares through OS window-exclusion APIs. (not read: fetch limit)
- [Ray](https://rayfinance.app/) — Local-first AI finance assistant that reads bank data through Plaid, keeps it encrypted on the machine and strips PII before anything reaches the model. (not read: fetch limit)

## Packages and tools

- [Seedance 2.0](https://seed.bytedance.com/) — ByteDance's video model with native audio, multi-shot output and up to 12 reference files. · area: ai-llm
- [Kling](https://klingai.com/) — Kuaishou's video model; 3.0 does native 4K at 60fps and clips up to 3 minutes. · area: ai-llm
- [Higgsfield](https://higgsfield.ai/) — Hosted platform used to run Seedance and other video models. · area: ai-llm
- [fal.ai](https://fal.ai/) — Generative media inference platform that serves Seedance via API. · area: ai-llm
- [Skills Janitor](https://github.com/khendzel/skills-janitor) — Claude Code plugin to audit and tidy installed skills. · area: ai-llm
- [Plaid](https://plaid.com/) — Bank-data API that Ray uses to connect accounts. · area: utilities

## Worth exploring next

- Calling a video model such as Seedance through fal.ai's API from a Node.js job queue, with async polling and webhook callbacks for long renders.

## Source

- Issue on the web: https://www.stayingahead.com/p/seedance-still
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19d8c21734b3dfee)
