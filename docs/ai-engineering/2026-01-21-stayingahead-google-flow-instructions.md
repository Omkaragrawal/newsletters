---
title: "google flow instructions"
source: "Staying Ahead"
date: 2026-01-21
topic: ai-engineering
tags: [video-generation, generative-ai, prompt-engineering, ai-news]
link: "https://www.stayingahead.com/p/google-flow-instructions"
gmail_thread: "19be0c7d1248246d"
---

## Summary

Vaibhav Sisinty tests Google Flow, Google's AI filmmaking tool built on Veo 3.1, by making a short film-noir detective sequence without a camera or editing skills. He explains Flow's "Ingredients" feature (reference images that keep a character consistent across scenes), shares the five-part prompt structure he used, and reports where it broke: the look is convincing but objects don't behave physically (paper bends like rubber), scene transitions are rough, and the same prompt gives different takes each time, so choosing the take is the human's job. The issue opens with three AI news links (Claude for healthcare and life sciences, Notion testing custom MCPs and a computer-use agent, Claude Code working more autonomously) and three tools.

## Key takeaways

- A reusable shot-prompt template for video models: subject, environment, action, camera (shot size and movement) and mood/lighting, one clause each.
- Current video models know how things look, not how they behave: hand-object interaction and physics fail first, so plan shots that avoid close contact work.
- Character consistency from reference images is Flow's main strength over rivals; clips stay short (about 4 seconds), so longer pieces mean stitching many generations.
- Numbers from the test: 28 minutes, 12 generations for 4 usable shots, 12% of the $19.99/month plan's credits; serious use pushes toward the $249.99/month Ultra tier.
- Good fits: concept films, marketing variations, rapid prototyping, branded content with recurring characters; poor fits: long-form, dialogue-heavy or physically complex scenes.
- Platform risk: Google has discontinued many products, including Flow's predecessor VideoFX, so don't build a workflow that depends on it staying around.

## Links

### News

- [Claude for healthcare and life sciences](https://www.anthropic.com/news/healthcare-life-sciences) — Anthropic's announcement of Claude offerings for healthcare and life-sciences work. (not read: fetch limit)
- [Notion testing custom MCPs, workers and a computer-use agent](https://www.testingcatalog.com/notion-testing-custom-mcps-workers-and-computer-use-agent/) — TestingCatalog report that Notion is trying custom MCP connections, background workers and an agent that operates a computer. (not read: fetch limit)
- [Enabling Claude Code to work more autonomously](https://www.anthropic.com/news/enabling-claude-code-to-work-more-autonomously) — Anthropic post on Claude Code features for longer unattended runs. (not read: fetch limit)

### The tool

- [Flow](https://labs.google/flow/about) — Google Labs' text-prompted filmmaking tool on Veo 3.1 with camera control, scene building and reference-image "Ingredients". (not read: fetch limit)

## Packages and tools

- [Google Flow](https://labs.google/flow/about) — AI filmmaking tool on Veo 3.1; keeps characters consistent from reference images. · area: ai-llm
- [MemOS](https://github.com/MemTensor/MemOS) — Open-source memory operating system for AI agents that stores and retrieves conversational context across sessions. · area: ai-llm
- [Medeo AI](https://www.medeo.app/) — AI medical scribe that turns doctor-patient conversations into clinical notes. · area: ai-llm
- [SkillStack](https://skillstack.me/) — Paid, curated marketplace for Claude Code skills, agents and workflows. · area: ai-llm

## Worth learning next

- Agent memory layers (MemOS and similar) and how they compare with a vector store you run yourself.
- Structured prompt templates as code: generating many prompt variants from fields for any generative API.

## Source

- Issue on the web: https://www.stayingahead.com/p/google-flow-instructions
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19be0c7d1248246d)
