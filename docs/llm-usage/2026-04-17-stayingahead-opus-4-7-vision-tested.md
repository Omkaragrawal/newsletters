---
title: "opus 4.7 tested"
source: "Staying Ahead"
date: 2026-04-17
topic: llm-usage
tags: [claude, multimodal, model-comparison, gemini, prompting]
link: "https://newsletter.stayingahead.com/p/better-vision"
gmail_thread: "19d9b73fc2ac2852"
---

## Summary

A hands-on test of Anthropic's claim that Claude Opus 4.7 has "substantially better vision". The author ran four image tasks (a cluttered checkout screen, a physics diagram, a tense meeting photo and a messy Kanban board) through Opus 4.7, Opus 4.6 and Gemini 3.1 Pro. Opus 4.7 won three and drew one, but the gain was in reasoning from the image rather than in raw perception. The issue also rounds up the week's AI news and three tools.

## Key takeaways

- The improvement is in the inference layer, not perception: Opus 4.7 sees about as well as 4.6, but goes further from image to insight to action (for example, catching a duplicated currency symbol in a Pay button and duplicate card IDs on a board).
- Gemini 3.1 Pro was the clearest step-by-step explainer on the physics problem (all three got 2.96 m/s²), but on an ambiguous AI-generated image it spent its answer noting the image was synthetic instead of reasoning about the scene.
- Route by need: the author keeps Opus 4.7 for tasks that need deep inference from visuals, because its tokens cost more and the gap is not wide enough for every image task.
- Good vision tests separate "what is in the image" from "what does it mean and what should be done", with planted problems you already know the answer to.

## Links

### News

- [Devin in Windsurf](https://cognition.ai/blog/devin-in-windsurf) — Cognition's announcement of Devin built into the Windsurf IDE. (not read: fetch limit)
- [Gemini app for Mac now available](https://workspaceupdates.googleblog.com/2026/04/now-available-gemini-app-for-mac.html) — Google Workspace update on the native Gemini macOS app. (not read: fetch limit)
- [OpenAI updates the Codex desktop app](https://venturebeat.com/technology/openai-drastically-updates-codex-desktop-app-to-use-all-other-apps-on-your-computer-generate-images-preview-webpages) — Codex desktop gains the ability to operate other apps, generate images and preview web pages. (not read: fetch limit)

### The tests

- [Opus 4.7 launch post on X](https://x.com/claudeai/status/2044785261393977612) — Anthropic's launch thread with the Mythos Preview comparison numbers. (not read: failed)
- [Prompt book with all prompts and outputs](https://docs.google.com/document/d/1XCSp2c5ullPEV2FfME8xUgVSe6N-057OR3tSTnoQo8Q/edit) — The four prompts, input images and each model's full answer, to rerun the tests. (not read: fetch limit)

## Packages and tools

- [X-Pilot](https://www.x-pilot.ai/) — Turns a PDF, deck or document into a narrated course video, editable with plain-English commands. · area: ai-llm
- [ClayHog](https://www.clayhog.com/) — Tracks how a brand appears in answers from ChatGPT, Gemini, Perplexity, Google AI and Claude. · area: ai-llm
- [Avec](https://www.avec.ai/) — iOS email app that shows important Gmail messages one at a time and learns from swipes. · area: utilities

## Worth learning next

- Build a small multimodal eval set with planted defects for your own UI screenshots and dashboards.
- Model routing by task difficulty to keep expensive models for the requests that need them.

## Source

- Issue on the web: https://newsletter.stayingahead.com/p/better-vision
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19d9b73fc2ac2852)
