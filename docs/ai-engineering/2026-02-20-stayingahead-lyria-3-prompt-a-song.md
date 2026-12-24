---
title: "[PDF] Prompt a Song"
source: "Staying Ahead (Vaibhav Sisinty)"
date: 2026-02-20
topic: ai-engineering
tags: [music-generation, multimodal, gemini, ai-news]
link: "https://www.stayingahead.com/p/pdf-prompt-a-song"
gmail_thread: "19c7af3fd0d5d23c"
---

## Summary

A hands-on review of Google DeepMind's Lyria 3 music model, which shipped straight into the Gemini app ("Create Music") rather than only as an API. It produces 30-second tracks with vocals, auto-generated or user-supplied lyrics and AI cover art, from a text prompt, a photo or a video clip. The author runs six tests: a 90s Bollywood number (catchy but more generic pop), a K-pop and Carnatic mashup (the Indian classical part got lost), image-to-music with and without a prompt, custom lyrics (followed exactly, including backing vocals in parentheses), a tension-then-goofy meme track (the comic drop never came) and a pet-perspective R&B ballad. The issue also lists three news items and three AI tools.

## Key takeaways

- Distribution beats raw quality: Suno still makes longer and more creative tracks, but Lyria 3 reached an app with about 750 million users overnight, which is the bigger competitive threat.
- Image-to-music with no text prompt produces literal descriptions of the photo; image plus a text prompt is where the feature becomes useful.
- Lyria follows custom lyrics faithfully and treats text in parentheses as backing vocals, per DeepMind's prompt guide; short lyrics get repeated to fill 30 seconds.
- The 30-second cap limits complex prompts (multi-section genre fusions, tonal shifts like a serious build into a comic drop) and, the author guesses, keeps copyright risk and compute down.
- Subtle emotional direction (passive-aggressive sass) does not come through; broad genre and instrumentation do.

## Links

### News

- [Indian AI lab Sarvam's new models are a major bet on the viability of open-source AI (TechCrunch)](https://techcrunch.com/2026/02/18/indian-ai-lab-sarvams-new-models-are-a-major-bet-on-the-viability-of-open-source-ai/) — News on Sarvam's new open models built for India. (not read: fetch limit)
- [Gemini 3.1 Pro (Google blog)](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-3-1-pro/) — Google's announcement of its Gemini 3.1 Pro model. (not read: fetch limit)
- [OpenAI, Reliance partner to add AI search to JioHotstar (TechCrunch)](https://techcrunch.com/2026/02/19/openai-reliance-partner-to-add-ai-search-to-jiohotstar/) — JioHotstar gets conversational text and voice search across several languages with personalised recommendations, and ChatGPT gets JioHotstar suggestions and links, as part of OpenAI's push in India.

### The tests

- [A new way to express yourself: Gemini can now create music (Google blog)](https://blog.google/innovation-and-ai/products/gemini-app/lyria-3/) — Google's launch post for Lyria 3 in the Gemini app, including its suggestion to make a song from a pet's point of view. (not read: fetch limit)
- [Gemini music](https://gemini.google.com/music) — The Gemini app's Create Music entry point used for every test. (not read: fetch limit)

## Packages and tools

- [Lyria 3](https://blog.google/innovation-and-ai/products/gemini-app/lyria-3/) — Google DeepMind's music generation model; 30-second tracks with vocals from text, image or video. · area: ai-llm
- [Dokie AI](https://dokie.ai/) — AI presentation maker that builds full slide decks from text, documents or a topic. · area: ai-llm
- [Lindy AI](https://lindy.ai/) — No-code AI assistant that triages email, drafts replies, preps meetings and sends follow-ups across 3,000+ app integrations. · area: ai-llm
- [Scira AI](https://scira.ai/) — Open-source AI search engine (formerly MiniPerplx) that splits a query into sub-tasks, searches live sources and returns cited answers with 10+ LLMs. · area: ai-llm

## Worth learning next

- Content provenance for generated media (SynthID, C2PA) if you store or serve user-generated AI content.
- How async generation APIs are designed: job submission, polling or webhooks, and signed, expiring download URLs for large assets.

## Source

- Issue on the web: https://www.stayingahead.com/p/pdf-prompt-a-song
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19c7af3fd0d5d23c)
