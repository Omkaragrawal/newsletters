---
title: "prompt: make a movie"
source: "Staying Ahead (Vaibhav Sisinty)"
date: 2026-02-13
topic: ai-engineering
tags: [video-generation, ai-news, multimodal]
link: "https://www.stayingahead.com/p/hollywood-producer-prompt"
gmail_thread: "19c56d8daba79ddf"
---

## Summary

A hands-on review of ByteDance's Seedance 2.0 video model. Its headline feature is reference-based generation: a single request can combine up to 9 images, 3 video clips and 3 audio files, each used as a reference for one aspect (style, motion, camera work, rhythm, character look), and an "All-Round Reference" mode lifts camera moves, pacing and transitions from one video and applies them to new characters and scenes. The author runs five tests (fluids, motion, a creative prompt, anime, a Titanic scene) and finds texture and motion consistency better than Sora or Runway, with failures on very complex prompts and odd body motion at the end of clips. The issue also lists three AI tools and three TechCrunch news items, and notes the copyright fight that is likely to follow.

## Key takeaways

- The workflow shift is from "prompt and hope" to directing with references: supply example footage for camera and pacing, images for characters and style, and audio for rhythm, then iterate.
- Multimodal inputs are typed by role: the same model treats each uploaded asset as a reference for a specific attribute, which is a useful pattern for any generative API design.
- Quality limits remain: over-complicated prompts lose coherence, and anatomy errors (an unnatural neck turn) still appear late in clips.
- Generating recognisable actors and characters immediately raised copyright issues; expect licensing deals or restrictions, as happened with Sora.
- Early access was restricted (Chinese phone numbers, Douyin accounts, long queues), so availability outside China lagged the hype.

## Links

- [Seedance 2.0 (ByteDance Seed)](https://seed.bytedance.com/en/seedance2_0) — ByteDance's product page for its multimodal, reference-driven video generation model. (not read: fetch limit)
- [Elon Musk's reaction to a Seedance 2.0 vs Genie 3 comparison (X)](https://x.com/elonmusk/status/2021636952077087210) — The viral post cited as a sign of how fast video models are improving. (not read: failed)
- [Threads' new "Dear Algo" AI feature lets you personalise your feed (TechCrunch)](https://techcrunch.com/2026/02/11/threads-new-dear-algo-ai-feature-lets-you-personalize-your-feed/) — News item: Threads lets users steer their feed's ranking with an AI feature. (not read: fetch limit)
- [OpenAI disbands mission alignment team (TechCrunch)](https://techcrunch.com/2026/02/11/openai-disbands-mission-alignment-team-which-focused-on-safe-and-trustworthy-ai-development/) — News item: OpenAI broke up the team focused on safe and trustworthy AI development. (not read: fetch limit)
- [Facebook adds new AI features, animated profile photos and backgrounds for text posts (TechCrunch)](https://techcrunch.com/2026/02/10/facebook-adds-new-ai-features-animated-profile-photos-and-backgrounds-for-text-posts/) — News item on Facebook's latest generative-AI features. (not read: fetch limit)
- [Seedance prompt guide (Google Doc)](https://docs.google.com/document/d/1iZsZfk1BO2yrH9QREO8qElrlP4J6hJ6WxIYGiOtuZcI/edit) — The author's shared collection of the prompts used for the tests. (not read: fetch limit)

## Packages and tools

- [Seedance 2.0](https://seed.bytedance.com/en/seedance2_0) — ByteDance's reference-driven multimodal video generation model. · area: ai-llm
- [Avoice](https://www.avoice.co/) — AI workspace for architecture firms covering design workflow, documentation and collaboration. · area: ai-llm
- [Visla](https://www.visla.us/) — AI video creation and editing platform that builds videos from scripts, prompts or footage. · area: ai-llm

## Worth learning next

- How generative media APIs are exposed (async jobs, polling or webhooks, large asset uploads) if you ever integrate one into a backend.
- Content provenance and watermarking (C2PA) as video generation becomes indistinguishable from real footage.

## Source

- Issue on the web: https://www.stayingahead.com/p/hollywood-producer-prompt
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19c56d8daba79ddf)
