---
title: "GBrain."
source: "AI by Aakash"
date: 2026-05-28
topic: llm-usage
tags: [agent-memory, hermes-agent, personal-knowledge, coding-agents, ai-news]
link: "https://www.aibyaakash.com/p/gbrain"
gmail_thread: "19e703541449b608"
---

## Summary

Aakash Gupta reviews GBrain, Garry Tan's open-source memory system that builds a persistent, cited knowledge base on top of an agent (Hermes Agent or OpenClaw on Telegram) from everything you say, share and record. It files people, articles, decisions and call transcripts into pages, runs a nightly maintenance cycle that updates facts and flags contradictions, and answers questions with citations back to your own sources. The post gives the install commands, three use cases (preferences, synthesising weeks of reading, conclusions you keep re-deriving) and two idea-generation modes. The news section covers xAI's Grok Build coding agent, Opus 4.8 and Anthropic's valuation, Karpathy joining Anthropic, Uber exhausting its 2026 AI budget, and Codex /goal.

## Key takeaways

- The difference from a wiki or plain RAG: GBrain consolidates. A scheduled overnight run rewrites pages when new information contradicts old, repairs citations and flags conflicting sources, so memory improves instead of only growing.
- Answers cite the exact source page and say so when the information isn't there, rather than guessing.
- Setup: `bun install -g github:garrytan/gbrain`, `gbrain init --pglite`, `gbrain skillpack scaffold --all`, `gbrain doctor` (aim for a health score of 70+), then `gbrain autopilot --install` first, because without the night cycle the brain stops growing.
- It needs about two weeks of normal use before answers get useful; a meeting-sync integration adds every call with per-person pages and topic timelines.
- `gbrain brainstorm` combines nearby ideas from your notes and `gbrain lsd` forces far-apart ones together; each run costs roughly $0.20-0.40 in LLM calls, so use them before real decisions, not casually.
- Plan mode is the coding-agent feature to watch: Grok Build shows every proposed change before touching files, plus up to eight parallel sub-agents and a 2M-token window.
- Uber reportedly used its full 2026 AI budget in four months with 70% of committed code AI-generated, yet can't tie it to more shipped features; expect ROI scrutiny on coding agents.

## Links

- The week's news and resources were linked only through tracking redirects in the email: Grok Build (xAI's terminal coding agent with plan mode), Anthropic's Opus 4.8 release, $47B ARR and $965B valuation round, a benchmark showing Opus 4.8 trailing GPT-5.5 on agentic terminal coding, Andrej Karpathy joining Anthropic for pre-training, Uber burning its 2026 AI budget in four months, OpenAI pitching GPT-5.5 Cyber to Japan, Chris Olah speaking at the Vatican with Pope Leo XIV's AI encyclical, Codex adding /goal and Computer Use, Alibaba's Qwen 3.7 Max agent model, SpaceX's planned $1.75T IPO and orbital data-centre talks, Karpathy's autoresearch and wiki pattern, and the author's Product Growth deep dive on GBrain with a PM OS. (not read: fetch limit)

## Packages and tools

- [GBrain](https://github.com/garrytan/gbrain) — Open-source self-maintaining personal memory for Hermes Agent or OpenClaw, with nightly consolidation, cited answers and brainstorm modes. · area: ai-llm
- [Hermes Agent](https://github.com/NousResearch/hermes-agent) — Nous Research's self-hosted agent that GBrain runs inside. · area: ai-llm
- [PGlite](https://www.npmjs.com/package/@electric-sql/pglite) — Embedded Postgres in WASM, used by `gbrain init --pglite` for local storage. · area: databases-orms

## Worth learning next

- Compare GBrain's consolidation loop with your own newsletter knowledge base: what would a nightly "contradiction check" look like there?
- Look at how plan mode and parallel sub-agents work in Claude Code, Codex and Grok Build before your team standardises on one.

## Source

- Issue on the web: https://www.aibyaakash.com/p/gbrain
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19e703541449b608)
