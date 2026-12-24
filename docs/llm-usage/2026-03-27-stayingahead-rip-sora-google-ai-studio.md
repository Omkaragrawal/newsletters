---
title: "rip sora"
source: "Staying Ahead"
date: 2026-03-27
topic: llm-usage
tags: [ai-app-builders, vibe-coding, gemini, firebase, ai-news]
link: "https://www.stayingahead.com/p/rip-sora"
gmail_thread: "19d2f69ee1c26256"
---

## Summary

Vaibhav Sisinty's issue reviews last week's overhaul of Google AI Studio, which is now a full-stack, browser-based app builder: a coding agent called Antigravity, running on Gemini 3.1 Pro, generates frontend and backend, adds Firebase for database and login when needed, and reads API keys from a built-in Secrets Manager. He tests it with three prompts (a multiplayer brainstorming board over WebSockets, a Google Maps city guide with stored search history, and a multiplayer trivia game) and judges it ahead of other vibe-coding tools because Google already owns the whole stack. The news section covers OpenAI shutting down Sora (the subject line), Anthropic confirming it is testing a new model called Mythos after a data leak, and Google's push to get users to switch to the Gemini app; three tools of the week round it off.

## Key takeaways

- The agent builds literally from the brief: the brainstorming board first shipped without the room-code join flow and needed a second prompt, so spell out every flow (join, auth, persistence) up front.
- Apps that call external APIs fail on first load until the key is added in Secrets Manager; add keys before generating, then refresh.
- AI Studio's edge over Lovable-style builders is owning the backend pieces (Firebase auth and Firestore, Maps, hosting) rather than partnering with Supabase for them.
- Detailed prompts (features, data sources, sync method, visual style) work as templates: the three in the issue specify real-time sync, data stores and UI in a few sentences each.
- Good use for a backend engineer: fast throwaway prototypes and demos; anything going to production still needs your own review of auth, data model and secrets handling.

## Links

### News

- [OpenAI pulls the plug on Sora](https://www.opb.org/article/2026/03/24/openai-pulls-the-plug-on-sora-the-viral-ai-video-app-that-sparked-deepfake-concerns) — OpenAI shutting down its Sora video app; the issue's own link is a BBC story shown only as an image, and this report was found by search. (not read: fetch limit)
- [BBC news story](https://www.bbc.com/news/articles/c3w3e467ewqo) — The BBC item in the news block, linked from an image without a headline. (not read: fetch limit)
- [Anthropic says it is testing Mythos after a data leak revealed it](https://fortune.com/2026/03/26/anthropic-says-testing-mythos-powerful-new-ai-model-after-data-leak-reveals-its-existence-step-change-in-capabilities/) — Fortune on Anthropic confirming a new, more capable model after it leaked. (not read: fetch limit)
- [Switch to the Gemini app](https://blog.google/innovation-and-ai/products/gemini-app/switch-to-gemini-app/) — Google's post on moving users to the Gemini app. (not read: fetch limit)

### Example apps built in the issue

- [Brainstorm Board](https://ai.studio/apps/df144e24-00e3-48af-906f-2b1e05a22a09) — Multiplayer sticky-note board with upvotes and room codes. (not read: fetch limit)
- [CityScout](https://ai.studio/apps/5e950f94-1381-4f35-8cda-a82ea094bb67) — City search with Google Maps pins by category and stored history. (not read: fetch limit)
- [Neon Trivia](https://ai.studio/apps/3e42545c-385d-4f1f-94dc-6350e597a2a0) — Hosted multiplayer trivia with timers and a live leaderboard. (not read: fetch limit)

## Packages and tools

- [Google AI Studio Build](https://aistudio.google.com/build) — Browser-based full-stack app builder driven by the Antigravity agent on Gemini 3.1 Pro, with Firebase and a Secrets Manager. · area: ai-llm
- [Firebase](https://firebase.google.com/) — Auth and Firestore database the agent wires in when an app needs login or persistence. · area: databases-orms
- [Dimension](https://dimension.dev/) — Proactive assistant for engineering teams that pulls context from calendar, email, Slack and Drive to act before you ask. · area: ai-llm
- [Moda](https://moda.app/) — Brand-aligned design agent producing editable presentations and marketing assets; raised a $7.5M seed. · area: ai-llm
- [Omma by Spline](https://omma.build/) — AI canvas that turns prompts plus CSV, JSON or 3D files into interactive web experiences using parallel agents. · area: frontend-ui

## Worth learning next

- Review what an AI builder generates for auth and Firestore security rules before trusting it with real data.
- WebSocket room and presence patterns, the core of the multiplayer prompts here, in a Node.js backend.

## Source

- Issue on the web: https://www.stayingahead.com/p/rip-sora
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19d2f69ee1c26256)
