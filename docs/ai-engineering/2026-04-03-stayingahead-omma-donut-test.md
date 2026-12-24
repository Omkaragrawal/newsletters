---
title: "omma vs blender guru"
source: "Staying Ahead (Vaibhav Sisinty)"
date: 2026-04-03
topic: ai-engineering
tags: [ai-tools, ai-app-builders, open-weights, ai-news]
link: "https://www.stayingahead.com/p/the-donut-test"
gmail_thread: "19d53315ee50c3be"
---

## Summary

Vaibhav Sisinty puts Omma, Spline's new "describe anything and it builds it" tool for 3D scenes and interactive pages, through the Blender Guru donut test. Photoreal 3D objects fail badly (icing in the wrong place, a teacup clipping through the table, a pour animation that pours into nothing), but a one-prompt studio landing page and a five-slide pitch deck come out polished and publishable. The issue also rounds up Gemma 4, OpenAI buying the TBPN show, ElevenLabs' music app and three tools: Noon, Roger AI and Atomic.

## Key takeaways

- Judge generative builders on their headline claim: Omma's interactive UI layer (tooltips, animation triggers, slide navigation) was good, but its 3D geometry and physics, the core pitch, broke on simple objects.
- One-prompt web pages and decks are now table stakes (Framer, Bolt do them too); differentiation is moving to mixing 3D and UI in one canvas.
- Gemma 4 is an Apache 2.0 open-model family in four sizes (E2B and E4B for edge, a 26B mixture-of-experts and a 31B dense model) with function calling, JSON output, up to 256K context and image and video input.
- Atomic is a local-first, open-source notes knowledge graph with semantic search and an MCP server, so Claude or Cursor can query your notes.

## Links

### News

- [Gemma 4](https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/) — Google's most capable open models so far, aimed at reasoning and agent tasks, in four sizes from phone-scale to workstation-scale, Apache 2.0 licensed, with 256K context and 140+ languages.
- [OpenAI acquires TBPN, the buzzy founder-led business talk show](https://techcrunch.com/2026/04/02/openai-acquires-tbpn-the-buzzy-founder-led-business-talk-show/) — TechCrunch on OpenAI buying the tech business talk show. (not read: fetch limit)
- [ElevenLabs releases a new AI-powered music generation app](https://techcrunch.com/2026/04/02/elevenlabs-releases-a-new-ai-powered-music-generation-app/) — TechCrunch on ElevenLabs' standalone music-generation app. (not read: fetch limit)

### Tools of the week

- [Noon](https://noon.design/) — A dual-canvas design tool where the design is the production code, with no handoff step; raised $44M. (not read: fetch limit)
- [Roger AI](https://tryroger.xyz/) — An on-screen AI guide that watches what you're doing in Figma, Excel or Photoshop and walks you through tasks. (not read: fetch limit)
- [Atomic](https://atomicapp.ai/) — Local-first app that turns freeform notes into a linked knowledge graph with semantic search, wiki articles and chat; open source with MCP support.

### The test

- [Omma](https://omma.build/) — Spline's prompt-to-3D-scene, website and deck builder that the issue tests. (not read: fetch limit)

## Packages and tools

- [Omma](https://omma.build/) — Prompt-to-interactive 3D scenes, sites and decks from the Spline team. · area: ai-llm
- [Atomic](https://atomicapp.ai/) — Open-source notes knowledge graph with semantic search and an MCP server. · area: ai-llm
- [Gemma 4](https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/) — Google's Apache 2.0 open-weight model family, E2B to 31B. · area: ai-llm
- [Noon](https://noon.design/) — Design canvas that emits production code. · area: frontend-ui

## Worth learning next

- Running Gemma 4's small variants locally (Ollama or similar) for cheap function-calling tasks in a Node.js service.
- Exposing your own notes or docs to coding agents through an MCP server, as Atomic does.

## Source

- Issue on the web: https://www.stayingahead.com/p/the-donut-test
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19d53315ee50c3be)
