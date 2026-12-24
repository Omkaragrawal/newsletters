---
title: "This week on How I AI: GPT 5.5, Claude Design, and GPT Images 2.0 hands-on reviews"
source: "Lenny's Newsletter (How I AI)"
date: 2026-04-27
topic: llm-usage
tags: [model-comparison, coding-agents, codex, ai-design-tools, vibe-coding, api-first]
link: "https://www.lennysnewsletter.com/p/this-week-on-how-i-ai-gpt-55-claude"
gmail_thread: "19dcf7c9dc6b88ab"
---

## Summary

The weekly round-up of three How I AI episodes. Claire Vo puts GPT-5.5 through hard real tasks: a six-hour autonomous migration of 2 million messy rows and reverse-engineering a proprietary Bluetooth speaker protocol. She also tests Claude Design and GPT Images 2.0 on landing pages, decks and brand kits. The third episode features Jason Levin, who grew Memelord to $100K ARR on no-code tools and rebuilt it as an API-first product for agents. Each episode links to written workflow walkthroughs.

## Key takeaways

- A "I trust you, make the call, spawn a subagent, test, repair, get it production-ready" prompt let GPT-5.5 run a data migration autonomously for almost six hours with one approval request: give long-running agents authority and a definition of done, not step-by-step steering.
- GPT-5.5 is overkill for everyday tasks (17 minutes thinking about a child's subtraction app), but at $30/$180 per million input/output tokens (Pro) it was still cheaper than engineer time on genuinely hard problems.
- Given packet captures, Bluetooth profiling output and vendor documentation, GPT-5.5 decoded a proprietary bitmap encoding and transport that other models couldn't; context gathering is the human's job.
- Claude Design starts from your imported design system and is strong for marketing pages and decks, weaker for product UX; each tweak takes 5 to 10 minutes, so Figma still wins on iteration speed.
- Google's proposed Design MD format describes design systems to AI agents, a sign that design systems are becoming agent inputs.
- "No UX is the best UX": as agents become customers, make sure an API key waits at the end of every human flow.

## Links

### GPT-5.5 review

- [My GPT-5.5 review: a 6-hour autonomous task and the Bluetooth hack](https://www.chatprd.ai/how-i-ai/openai-gpt-5.5-review) — Claire's written review of where GPT-5.5 shines and where it's wasted. (not read: fetch limit)
- [Reverse-engineer a proprietary hardware protocol with AI](https://chatprd.ai/how-i-ai/workflows/reverse-engineer-a-proprietary-hardware-protocol-with-ai) — Workflow for collecting sniffer and profiling data and handing it to the model to decode a device protocol. (not read: fetch limit)
- [Perform an autonomous data migration with an AI agent](https://www.chatprd.ai/how-i-ai/workflows/perform-an-autonomous-data-migration-with-an-ai-agent) — The prompt and setup behind the six-hour, 2-million-row migration. (not read: fetch limit)
- [Automate security vulnerability remediation with AI](https://www.chatprd.ai/how-i-ai/workflows/automate-security-vulnerability-remediation-with-ai) — Using the agent to find and fix vulnerabilities across a codebase. (not read: fetch limit)

### Claude Design and GPT Images 2.0

- [Claude Design and GPT Images 2.0 put to the test](https://www.chatprd.ai/how-i-ai/claude-design-and-gpt-images-2-building-landing-pages-slides-and-brand-kits) — Side-by-side results for landing pages, slides and brand kits. (not read: fetch limit)
- [Generate a professional brand kit with GPT Images 2.0](https://www.chatprd.ai/how-i-ai/workflows/how-to-generate-a-professional-brand-kit-with-gpt-images-2-0) — Multi-page brand kits with proper text rendering and layout. (not read: fetch limit)
- [Convert an article into a polished slide deck with AI](https://www.chatprd.ai/how-i-ai/workflows/how-to-convert-an-article-into-a-polished-slide-deck-with-ai) — Article plus design system in, on-brand deck out, including code-based animated elements. (not read: fetch limit)
- [Build a high-fidelity landing page with Claude Design](https://www.chatprd.ai/how-i-ai/workflows/how-to-build-a-high-fidelity-landing-page-with-claude-design) — Step-by-step landing page build and what to override (italic serif fonts). (not read: fetch limit)

### Memelord with Jason Levin

- [Jason Levin's workflows for agentic memes, vibe coding and hardware hacking](https://www.chatprd.ai/how-i-ai/jason-levins-workflows-for-agentic-memes-vibe-coding-and-hardware-hacking) — Episode write-up on rebuilding a no-code SaaS as an API for agents. (not read: fetch limit)
- [Build a bedside keyboard for idea capture with Raspberry Pi and ChatGPT](https://www.chatprd.ai/how-i-ai/workflows/build-a-custom-bedside-keyboard-for-idea-capture-with-raspberry-pi-and-chatgpt) — A personal one-user tool built with AI help. (not read: fetch limit)
- [Build free marketing tools as lead magnets using AI code assistants](https://www.chatprd.ai/how-i-ai/workflows/build-free-marketing-tools-as-lead-magnets-using-ai-code-assistants) — Marketers vibe-coding small viral tools in Cursor instead of writing e-books. (not read: fetch limit)
- [Automate meme marketing with an AI agent and OpenClaw](https://www.chatprd.ai/how-i-ai/workflows/automate-meme-marketing-with-an-ai-agent-and-openclaw) — An agent that produces and posts memes on a schedule. (not read: fetch limit)

## Packages and tools

- [Codex](https://openai.com/codex/) — OpenAI's coding agent; `/personality` changes the default tone · area: ai-llm
- [Claude Design](https://www.anthropic.com/) — Anthropic's design tool that builds pages and decks from an imported design system · area: ai-llm
- [Figma](https://www.figma.com/) — Design tool, still faster for hands-on iteration · area: frontend-ui
- [Cursor](https://cursor.com/) — AI code editor used by Memelord's marketers · area: ai-llm
- [Bubble](https://bubble.io/) — No-code app builder Memelord first ran on (395 workflows) · area: utilities
- [openclaw](https://www.npmjs.com/package/openclaw) — Open-source personal AI agent used to automate meme posting · area: ai-llm

## Worth learning next

- Designing prompts and guardrails for multi-hour autonomous agent runs (approval points, tests as the definition of done).
- Making a backend API-first for agent customers: API keys, usage-based billing, clear errors.
- Rate limiting basics for public APIs, the lesson Memelord learned on day two.

## Source

- Issue on the web: https://www.lennysnewsletter.com/p/this-week-on-how-i-ai-gpt-55-claude
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19dcf7c9dc6b88ab)
