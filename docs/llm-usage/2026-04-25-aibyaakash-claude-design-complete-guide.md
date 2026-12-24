---
title: "Claude Design."
source: "AI by Aakash"
date: 2026-04-25
topic: llm-usage
tags: [claude, ai-prototyping, ai-news, ai-pricing, ai-pm]
link: "https://www.aibyaakash.com/p/claude-design"
gmail_thread: "19dc20f87e4924e6"
---

## Summary

A weekly AI news round plus a hands-on guide to Anthropic's Claude Design, a tool that turns a prompt into a clickable prototype, slide deck or launch page you can share by link. The news leads with ChatGPT Images 2.0 (dense text and UI held up to 2K, web search when paired with a thinking model), then GPT-5.5's price jump, ChatGPT workspace agents, SpaceX's option to buy Cursor, and Claude's new consumer connectors. The guide covers the setup choices (Prototype tab, High Fidelity mode, the four clarifying questions), four prompt templates, and an order for fixing the first draft that saves tokens. It closes with honest notes on token cost and output quality.

## Key takeaways

- Fix Claude Design drafts in cost order: global Tweaks first (closed about 60% of the gap in the author's tests), direct click-to-Edit second (no tokens), Comments last and batched, since each send is a full model call.
- Answer the four up-front style questions boldly; "by-the-book" answers produced forgettable output, and it is easier to tone a bold draft down than to liven a bland one.
- Replace placeholder data (fake names, ".00" prices) before sharing a prototype, or reviewers critique the fakeness instead of the idea.
- A full prototype or 10-slide deck costs roughly $2-7 in tokens; heavy comment rounds can exhaust a Pro plan's weekly quota.
- GPT-5.5 input pricing is $5.00 per million tokens vs $0.63 at GPT-5's launch, an 8x rise in eight months, which the author reads as developers funding OpenAI's competing products.
- Turn on "Use speaker notes" for live decks so slides stay sparse and detail moves into notes.

## Links

### News

- [Introducing ChatGPT Images 2.0](https://openai.com/index/introducing-chatgpt-images-2-0/) — OpenAI's new image model with sharp small text, multilingual rendering, 2K output and a thinking mode that searches the web and checks its own drafts. (not read: fetch limit)
- [Introducing GPT-5.5](https://openai.com/index/introducing-gpt-5-5/) — OpenAI's agentic-work model launch in ChatGPT and Codex. (not read: fetch limit)
- [Aakash Gupta on GPT-5.5 pricing](https://x.com/aakashgupta/status/2047395591362396482) — Thread on the 8x input-price rise. (not read: failed)
- [OpenAI's GPT-5.5 and the ChatGPT super app](https://techcrunch.com/2026/04/23/openai-chatgpt-gpt-5-5-ai-model-superapp/) — Coverage framing GPT-5.5 as a step toward one ChatGPT app that competes with the developers paying for its API. (not read: fetch limit)
- [Introducing workspace agents in ChatGPT](https://openai.com/index/introducing-workspace-agents-in-chatgpt/) — Shared Codex-powered agents that run long workflows across tools for a team. (not read: fetch limit)
- [Aakash Gupta on workspace agents](https://x.com/aakashgupta/status/2047023640701776232) — Argues mid-tier SaaS AI add-ons just lost about 18 months of runway. (not read: failed)
- [SpaceX can buy Cursor for $60B or pay $10B](https://www.cnbc.com/2026/04/21/spacex-says-it-can-buy-cursor-later-this-year-for-60-billion-or-pay-10-billion-for-our-work-together.html) — The deal terms: an option to acquire later this year or a $10B payment for the collaboration. (not read: fetch limit)
- [Aakash Gupta on Colossus](https://x.com/aakashgupta/status/2046725431374877005) — The thesis that xAI's GPU cluster needs a software reason to exist. (not read: failed)
- [Connectors for everyday life](https://claude.com/blog/connectors-for-everyday-life) — Anthropic adds consumer connectors such as Tripadvisor, Booking.com, Instacart, Spotify, TurboTax, Uber and Thumbtack to Claude. (not read: fetch limit)
- [Aakash Gupta on aggregators joining Claude](https://x.com/aakashgupta/status/2047399619815231786) — Why supply aggregators are handing their customer relationships to AI. (not read: failed)

### Resources and tools

- [Aakash Gupta on LeCun's world models](https://x.com/aakashgupta/status/2046371351016161745) — Thread on whether LLMs are the endgame. (not read: failed)
- [LeWorldModel](https://le-wm.github.io/) — AMI Labs' 15M-parameter world model that plans on a single GPU, reported as 48x faster planning than foundation-model alternatives. (not read: fetch limit)
- [Aakash Gupta on six ways to hijack AI agents](https://x.com/aakashgupta/status/2045905440484266447) — Summary of a Google DeepMind study on corrupting what agents read, with exploit rates up to 86%. (not read: failed)
- [Cowork live dashboards](https://x.com/aakashgupta/status/2046331327780356219) — Claude Cowork building dashboards connected to apps and files, compared with BI seat prices. (not read: failed)
- [Memory on Claude Managed Agents](https://x.com/claudeai/status/2047421844311949513) — Public beta of cross-session memory stored as exportable files. (not read: failed)

### Claude Design guide

- [Claude Design](https://claude.ai/design) — Entry point for the tool, included in Pro, Max, Team and Enterprise plans. (not read: fetch limit)
- [Kling](https://kling.ai) — Video generator used for a looping hero background. (not read: fetch limit)
- [Mux](https://mux.com) — Video hosting used to get a streaming URL for that background. (not read: fetch limit)
- [motionsites.ai](https://motionsites.ai) — Free animation prompts pasted into Claude Design for motion effects. (not read: fetch limit)

### Beyond AI

- [Apple names John Ternus as next CEO](https://x.com/aakashgupta/status/2046445351130071454) — Take on why the board chose the hardware lead. (not read: failed)
- [GTA 5's $256M budget and $10B revenue](https://x.com/aakashgupta/status/2047389304192893293) — Simulation depth as the reason the game still earns in year 13. (not read: failed)
- [Why movie tie-in games died](https://x.com/aakashgupta/status/2047174132090184042) — HD asset budgets broke the economics of games tied to film release dates. (not read: failed)
- [The GTA V train isn't actually moving](https://x.com/aakashgupta/status/2046071868822782208) — The train teleports along a scripted path each frame. (not read: failed)

## Packages and tools

- [Claude Design](https://claude.ai/design) — Prompt-to-prototype, deck and landing-page builder from Anthropic with Tweaks, Edit and Comments. · area: ai-llm
- [ChatGPT Images 2.0](https://openai.com/index/introducing-chatgpt-images-2-0/) — OpenAI image model with reliable text and UI rendering. · area: ai-llm
- [Arize skills](https://github.com/Arize-ai/arize-skills) — Claude Code skills for exporting traces, running experiments and optimizing prompts (sponsor). · area: ai-llm
- [Kling](https://kling.ai) — AI video generation. · area: ai-llm
- [Mux](https://mux.com) — Video streaming API. · area: devops-infra

## Worth learning next

- Prototype an internal admin UI for a Node.js service in Claude Design and compare the export with hand-built HTML.
- Read up on indirect prompt injection against agents that browse or read documents (the DeepMind "six hijacks" work).

## Source

- Issue on the web: https://www.aibyaakash.com/p/claude-design
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19dc20f87e4924e6)
