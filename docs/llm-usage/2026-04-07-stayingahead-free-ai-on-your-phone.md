---
title: "free ai on your phone"
source: "Staying Ahead (Vaibhav Sisinty)"
date: 2026-04-07
topic: llm-usage
tags: [on-device-ai, open-weights, gemma, ai-tools, agent-skills]
link: "https://www.stayingahead.com/p/free-ai-on-your-phone"
gmail_thread: "19d681091378397d"
---

## Summary

Vaibhav Sisinty walks through running Google's Gemma 4 fully on a phone with the free Google AI Edge Gallery app, pitched as a no-cost, offline stand-in for paid chat and dictation subscriptions. Setup is two steps (install the app, then download a model once inside it, the 4B variant at about 3.6 GB). He tests four things: offline drafting, voice memo to structured draft in Audio Scribe, image prompts, and Agent Skills where the model picks a tool (map, Wikipedia lookup, mood music) on its own. A news roundup and three tools of the week open the issue.

## Key takeaways

- On-device models change the privacy story more than the connectivity one: with the model as a local file, prompts never leave the phone, which matters for sensitive drafts.
- Edge Gallery separates app and model: you download the model (E2B or E4B) once inside the app; the author recommends the 4B variant, about 3.6 GB.
- Audio Scribe goes straight from speech to a structured draft (subject line, paragraphs, tone) rather than raw transcript, though unlike system-wide dictation tools it lives inside one app.
- Agent Skills show local tool selection: the model decides which skill to call (an interactive map, a Wikipedia query, a music player) without being told, and users can toggle or add custom skills.
- Gemma 4 E2B is the base for Gemini Nano 4, expected built into Android flagships in late 2026, so the app is effectively a preview of on-device OS-level AI.

## Links

### News

- [OpenAI tests next-gen Image V2 model on ChatGPT and LM Arena](https://www.testingcatalog.com/openai-tests-next-gen-image-v2-model-on-chatgpt-and-lm-arena/) — Report that OpenAI is trialling a new image model in ChatGPT and on LM Arena. (not read: fetch limit)
- [Meta's plans for open-source AI models (Axios)](https://www.axios.com/2026/04/06/meta-open-source-ai-models) — Axios on Meta's next open-model moves. (not read: failed)
- [Behind the Curtain: Sam's superintelligence "new deal" (Axios)](https://www.axios.com/2026/04/06/behind-the-curtain-sams-superintelligence-new-deal) — Axios column on Sam Altman's pitch for a superintelligence-era social contract. (not read: failed)

### Tools of the week

- [Base44 Superagents](https://base44.com/superagents) — Describe-it-in-English background agents that connect to 200+ tools and report to WhatsApp or Telegram. (not read: fetch limit)
- [Lessie](https://lessie.ai/) — Intent-based people search across LinkedIn, podcasts and databases that returns scored contacts. (not read: fetch limit)
- [ThinkTask](https://www.thinktask.io/) — Project management with ChatGPT built in that turns meeting notes into assigned tasks and reports. (not read: fetch limit)

### The setup

- [Gemma 4](https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/) — Google's Apache 2.0 open models in four sizes, with E2B and E4B built to run offline on phones and small devices. (not read: fetch limit)

## Packages and tools

- [Gemma 4](https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/) — Open-weight model family; E2B and E4B run on-device. · area: ai-llm
- [Google AI Edge Gallery](https://github.com/google-ai-edge/gallery) — Free app for running open models locally on Android and iOS with chat, image, audio and agent-skill tabs. · area: ai-llm
- [Base44](https://base44.com/) — No-code app and agent builder; its Superagents run tasks in the background. · area: ai-llm
- [Wispr Flow](https://wisprflow.ai/) — System-wide AI dictation, the paid tool Audio Scribe is compared with. · area: utilities

## Worth learning next

- Trying a small Gemma 4 model locally (Ollama or LiteRT) for private, low-cost classification or drafting in a Node.js service.
- How on-device tool calling works with tight context and memory budgets.

## Source

- Issue on the web: https://www.stayingahead.com/p/free-ai-on-your-phone
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19d681091378397d)
