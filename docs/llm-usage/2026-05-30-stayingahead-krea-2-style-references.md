---
title: "prompts are cooked"
source: "Staying Ahead"
date: 2026-05-30
topic: llm-usage
tags: [image-generation, ai-tools, ai-agents, agent-evals]
link: "https://newsletter.stayingahead.com/p/re-coffee-shop"
gmail_thread: "19e78e6b675bc548"
---

## Summary

Vaibhav Sisinty tries Krea 2, Krea's first image model built in-house, whose pitch is control over how an image looks rather than just what is in it. Instead of burying style words in the prompt, you give it reference images (stackable, each with its own strength) or a moodboard, and it carries the visual language into new images; he runs the same plain coffee-cup prompt with no reference, one film-still reference, a moodboard and turned-up strength and randomness. His verdict: it rewards taste over prompt-writing, but for literal instruction-following or readable text in images, Nano Banana Pro or GPT Image 2 are still better. A news and tools section covers Cursor's Composer 2.5, an Anthropic dev-tools acquisition, Blackstone's TPU cloud deal and three agent products, including Polarity's sandboxed agent evals.

## Key takeaways

- For style, a reference image or moodboard beats adjectives in the prompt: the moodboard run produced clay mugs, linen and a rust-and-cream palette without any of those words being typed.
- Pick image models by task: Krea 2 ranked second for style transfer in a Contra Labs benchmark (0.14 behind GPT Image 2 on style fidelity) but is weaker on literal, prompt-led output and in-image text.
- Polarity's approach to agent evals is worth copying: run each agent task in an isolated Docker sandbox with real Postgres, Redis and S3 behind it, then score the run against behavioural rules rather than only the final answer.
- Scheduled agent runs (Manus Scheduled Tasks) now let you choose which agent runs each job, to trade cost against reliability on high-volume recurring work.

## Links

### News

- [Composer 2.5 (Cursor)](https://cursor.com/blog/composer-2-5) — Cursor's post on the new version of its in-house coding model. (not read: fetch limit)
- [Anthropic acquires a dev-tools startup used by OpenAI, Google and Cloudflare (TechCrunch)](https://techcrunch.com/2026/05/18/anthropic-has-acquired-the-dev-tools-startup-used-by-openai-google-and-cloudflare/) — Report on Anthropic buying a developer-tools company whose customers include its rivals. (not read: fetch limit)
- [Blackstone and Google Cloud TPU cloud (Google)](https://blog.google/innovation-and-ai/infrastructure-and-cloud/google-cloud/blackstone-tpu-cloud/) — Google's post on a TPU-based cloud partnership with Blackstone. (not read: fetch limit)

### Tools

- [Manus Scheduled Tasks](https://manus.im/docs/features/scheduled-tasks) — Docs for running Manus's agent on recurring schedules with results sent to email, files or apps. (not read: fetch limit)
- [Krea](https://www.krea.ai/) — The image platform where Krea 2 is available on paid plans. (not read: fetch limit)

## Packages and tools

- [Krea 2](https://www.krea.ai/) — Krea's in-house image model with stackable style references and moodboards; about 15 seconds per generation. · area: ai-llm
- [Manus](https://manus.im/docs/features/scheduled-tasks) — Autonomous agent; scheduled tasks can now pick which agent runs each job. · area: ai-llm
- [Polarity](https://www.polarity.so/) — Sandboxed agent-eval infrastructure running each task in Docker with real Postgres, Redis and S3, scored on behavioural rules. · area: testing
- [LobeHub](https://lobehub.com/) — Workspace for running a team of scheduled AI agents across providers, grown out of the open-source LobeChat. · area: ai-llm

## Worth learning next

- Evaluating backend coding agents in disposable Docker environments with real Postgres and Redis, scored on what they did rather than only the final diff.

## Source

- Issue on the web: https://newsletter.stayingahead.com/p/re-coffee-shop
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19e78e6b675bc548)
