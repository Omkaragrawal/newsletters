---
title: "Inside Ramp, the $32B Company Where AI Agents Run Everything | Geoff Charles"
source: "Peter Yang (Behind the Craft)"
date: 2026-03-15
topic: llm-usage
tags: [claude-code, agent-skills, ai-adoption, ai-native-teams, product-management]
link: "https://creatoreconomy.so/p/inside-ramp-the-32b-company-ai-agents-geoff-charles"
gmail_thread: "19cf1bb4e0117693"
---

## Summary

Podcast episode with Geoff Charles, Ramp's CPO, on running an AI-native company. He demos internal agents for customer research (a "voice of customer" agent that compresses about 8 days of research into 8 minutes), natural-language data analysis, and an "Inspect" agent that builds a production feature in minutes, and shows a Claude Code skill Ramp's PMs use to go from idea to spec. Other segments cover AI writing about half of Ramp's code, the PM role splitting in two directions, Ramp's L0-L3 framework for getting every employee building with AI, and the AI question Ramp asks every candidate. The email is cut off after the first of ten takeaways. Partial: outline and first takeaway only.

## Key takeaways

- Ramp's product-shaping Claude Code skill works in three phases: frame the problem (seven pushback questions such as "What's the job to be done?", "Why now?" and "What does this unlock?"), research (6 to 10 parallel agents scan competitors, sales calls, support tickets and the codebase, each writing a markdown file that gets synthesised), and shape the spec (a two-minute read with context, principles, evidence-backed requirements, alternatives and open questions).
- The research phase is a reusable pattern: fan out parallel sub-agents that each write findings to a file, then have the lead agent synthesise the files, instead of one long context doing everything.
- About 50% of Ramp's code is written by AI and the CPO expects around 80% soon; non-engineers ship production code there.
- Ramp used a staged L0-L3 framework to move every employee from not using AI to building with it, and screens candidates with an AI-specific interview question.
- The CPO's provocation for managers: management as a role may be fading, so aim to be the best builder.

## Links

- [Inside Ramp, the $32B Company Where AI Agents Run Everything](https://creatoreconomy.so/p/inside-ramp-the-32b-company-ai-agents-geoff-charles) — The full post, with all ten takeaways and the generalised copy-paste version of Ramp's PM skill. (not read: fetch limit)

## Packages and tools

- [Claude Code](https://www.anthropic.com/claude-code) — Anthropic's terminal coding agent; Ramp's PM skill runs in it. · area: ai-llm
- [Granola](https://www.granola.ai/) — Meeting-notes app with an MCP server that exposes meeting context to Claude, ChatGPT and Cursor (sponsor mention). · area: ai-llm

## Worth learning next

- Writing a Claude Code skill that interrogates a feature idea and produces a short spec, adapted for backend design docs.
- The parallel sub-agent research pattern: each agent writes to its own file, a lead agent merges them.

## Source

- Issue on the web: https://creatoreconomy.so/p/inside-ramp-the-32b-company-ai-agents-geoff-charles
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19cf1bb4e0117693)
