---
title: "prompt docx: qwen image"
source: "Staying Ahead (Vaibhav Sisinty)"
date: 2026-02-19
topic: ai-engineering
tags: [image-generation, benchmarking, multimodal, ai-news]
link: "https://www.stayingahead.com/p/prompt-docx-qwen-image"
gmail_thread: "19c76097ce8a4bdb"
---

## Summary

A side-by-side test of three image models on the hardest job for text-to-image systems: rendering legible, correct text inside a scene. Qwen Image 2.0 (free, no sign-up), the open-source FireRed-Image-Edit from Xiaohongshu's AI team, and GPT Image 1.5 each get five prompts with several text elements (a reversed neon sign in a rain-soaked window, five labels on an architect's desk, kanji lanterns on a Tokyo food stall, hand-painted lettering on a Havana taxi, seven signs in a record store). Qwen wins three of the five, GPT Image 1.5 wins the desk scene and ties on the food stall, and FireRed produces the best atmosphere but the least readable text. The author shares the prompts and a scoring template so readers can rerun the test on newer models. The issue opens with three TechCrunch news items and three AI startup tools.

## Key takeaways

- Atmosphere and text accuracy behave like separate capabilities: FireRed nailed lighting and texture yet failed most text, while Qwen got wording right with less polish, so judge image models on both axes separately.
- Every model hits a complexity ceiling: GPT Image 1.5 handled five text elements but not seven, and Qwen handled seven but still dropped one, so split prompts with many text elements into fewer per image or add text in post-processing.
- Only Qwen understood that a neon sign seen through glass should appear mirrored, a good example of a physical-reasoning test to include in your own eval prompts.
- A free model beat the paid default on text accuracy, so price is a weak proxy for quality on a specific task; keep a small repeatable test set and rerun it when new models ship.
- Non-Latin scripts are a clear tell: FireRed produced fake kanji strokes while GPT Image 1.5 rendered correct hiragana for the context.

## Links

### News

- [OpenClaw creator Peter Steinberger joins OpenAI (TechCrunch)](https://techcrunch.com/2026/02/15/openclaw-creator-peter-steinberger-joins-openai/) — The creator of the viral OpenClaw personal assistant (formerly Clawdbot and Moltbot) joined OpenAI to lead work on next-generation personal agents, while OpenClaw moves to a foundation as an open-source project with OpenAI's backing.
- [India has 100M weekly active ChatGPT users, Sam Altman says (TechCrunch)](https://techcrunch.com/2026/02/15/india-has-100m-weekly-active-chatgpt-users-sam-altman-says/) — India is OpenAI's second-largest market after the US and has the most student users; Altman also previewed partnerships with the Indian government ahead of the India AI Impact Summit.
- [Hollywood isn't happy about the new Seedance 2.0 video generator (TechCrunch)](https://techcrunch.com/2026/02/15/hollywood-isnt-happy-about-the-new-seedance-2-0-video-generator/) — The MPA and SAG-AFTRA condemned ByteDance's video model after clips showed famous actors' likenesses and Disney characters, and Disney and Paramount sent cease-and-desist letters.

### The test

- [FireRed-Image-Edit (GitHub)](https://github.com/FireRedTeam/FireRed-Image-Edit) — Apache-2.0 instruction-based image editing model trained with a pretrain, SFT and RL pipeline on top of Qwen-Image; it claims open-source state of the art on identity consistency and text rendering close to closed models.
- [AI Image Text Test Kit (Google Doc)](https://docs.google.com/document/d/1RQc8AX195BoyvFmuAjkeT6YgfFCWLa0ltjXkSn_s95A/edit) — The author's five full prompts, a scoring framework and a comparison template for testing text rendering on any image model. (not read: fetch limit)

## Packages and tools

- [Qwen Image 2.0](https://chat.qwen.ai/) — Alibaba's image model, free to use in Qwen Chat; won three of five text-rendering tests here. · area: ai-llm
- [FireRed-Image-Edit](https://github.com/FireRedTeam/FireRed-Image-Edit) — Open-source image editing foundation model from Xiaohongshu's FireRed team. · area: ai-llm
- [Balance](https://getbalance.ai/) — AI-native accounting firm automating bookkeeping, taxes and finance operations for small businesses. · area: ai-llm
- [Clam](https://tryclam.com/) — Semantic firewall that monitors and limits what AI agents can access and execute. · area: security
- [Piris Labs](https://pirislabs.io/) — Infrastructure startup focused on very low-latency AI inference. · area: ai-llm

## Worth learning next

- Building a small, versioned eval set for any generative model you integrate (prompts, rubric, scores), so model swaps are decided on data.
- Rendering exact text as an overlay (server-side image composition) instead of relying on the model when labels must be correct.

## Source

- Issue on the web: https://www.stayingahead.com/p/prompt-docx-qwen-image
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19c76097ce8a4bdb)
