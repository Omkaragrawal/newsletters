---
title: "The Sequence Radar - Issue 936: Last Week in AI: Gemini Talks, Astra Practices Law, Figure Folds Laundry, and Crusoe Powers It All"
source: "TheSequence"
date: 2026-09-20
topic: ai-engineering
tags: [ai-news, voice-agents, mcp, ai-research, reasoning-models]
link: "https://thesequence.substack.com/p/the-sequence-radar-issue-936-last"
gmail_thread: "1a0be85a23dc2704"
---

## Summary

The weekly AI roundup. The editorial compares building useful AI to building a car, where the engine (model) needs steering, transmission and fuel: Google's Gemini 3.8 Live models keep a voice conversation going while tools run in the background, OpenAI's Astra for Law shows how much a domain search index lifts a model, Figure's Helix 2.5 tests household skills in unseen homes, and Crusoe's $3.9B raise funds the compute underneath. It then summarises five research papers, three releases and ten funding and industry news items.

## Key takeaways

- Giving a model the right information environment matters: Astra for Law scored 54% on 200 legal research questions with its legal search index versus 38.7% with ordinary web search.
- Voice agents make latency a first-class design constraint: Gemini 3.8 Live Extended Thinking reasons and speaks at the same time while tool calls run in the background.
- Paper2Agent (Stanford) turns a paper's manuscript and code into validated MCP servers (tools, resources, prompts) that chat agents can call; 593 of 599 generated tools passed validation across 74 biology papers.
- When2Think trains a hybrid reasoning model to choose between no-think and think modes per problem, raising AIME24 Pass@3 from 46% to 56% while using 27.9% fewer tokens.
- Composing continual-learning mechanisms (data, function and weight anchors plus merged LoRA) lifted retention over 100 sequential tasks from 1.2% to 34.9%, where single mechanisms failed.

## Links

The email had only redirect links, so items are listed without URLs.

### Research

- Decoy Direction Optimization (Carnegie Mellon) — a post-hoc defence that plants a decoy refusal direction so abliteration attacks remove the decoy instead of real refusal behaviour, keeping attack success under 10% on six model families (not read: from issue text).
- Continual Learning Mechanisms Compose for Long-Horizon Memorization (Johns Hopkins) — combining several anti-forgetting mechanisms with merged LoRA gives a 28-fold retention gain over naive fine-tuning (not read: from issue text).
- Property-Aligned Fan-Out Retrieval via RL-Compiled Diffusion (Google Research, UIUC) — trains an LLM to fan out queries with set-level rewards, then distils it into a 54M-parameter diffusion retriever that is 12-20x faster (not read: from issue text).
- When2Think (Sungkyunkwan University, Microsoft) — difficulty-aware length control for hybrid reasoning models (not read: from issue text).
- Paper2Agent (Stanford) — builds MCP servers from research papers so their methods can be run in natural language (not read: from issue text).

### Releases

- Gemini 3.8 Live and Live Extended Thinking (Google) — live voice models with visual grounding, 97-language switching and background tool calls (not read: from issue text).
- Astra for Law (OpenAI) — GPT-6 Astra configured for legal work with a legal search index over 230M+ URLs (not read: from issue text).
- Helix 2.5 (Figure) — humanoid policy pretrained on human-behaviour data; whole-body household tasks rose from 9% to 56% success in 30 unseen homes (not read: from issue text).

### News

- Funding and business items: Profound ($180M), OpenAI talks at over $1.2T, Emulate (world models), Manus, Bain Capital Ventures Fund XI, Treble, Crusoe, Snap SPECS AR glasses, SoftBank's Arm-backed loan, and Nvidia's Jensen Huang rejecting antitrust waivers for frontier "pacing" (not read: from issue text).

## Packages and tools

- [Gemini Live API](https://ai.google.dev/gemini-api/docs/live) — Google's real-time voice and video API that the new Live models ship through · area: ai-llm
- [Model Context Protocol](https://modelcontextprotocol.io/) — Protocol Paper2Agent targets when it generates tools, resources and prompts from papers · area: ai-llm

## Worth learning next

- How background tool calls and interruption handling work in a real-time voice agent.
- Domain retrieval vs general web search as context for an LLM feature.

## Source

- Issue on the web: https://thesequence.substack.com/p/the-sequence-radar-issue-936-last
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0be85a23dc2704)
