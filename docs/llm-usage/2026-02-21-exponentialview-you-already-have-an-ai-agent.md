---
title: "You already have an AI agent."
source: "Exponential View"
date: 2026-02-21
topic: llm-usage
tags: [personal-agents, openclaw, agent-memory, automation, ai-workflows]
link: "https://www.exponentialview.co/p/the-boundary-of-tedium-has-moved"
gmail_thread: "19c7f44b0c05d462"
---

## Summary

Azeem Azhar describes running his first general-purpose personal agent: OpenClaw on a 64 GB Mac Mini, talking to him over WhatsApp and calling Claude models (mostly Sonnet, Opus for harder work). His frame is the "boundary of tedium": tasks too fiddly to do yourself but too specific to brief someone else, which is exactly where the agent now earns its keep. He gives concrete wins and an honest failure count; the setup details at the end are for paying members only.

## Key takeaways

- The "boundary of tedium" is the band of work too boring to do and too awkward to delegate (CRM grooming, filing, follow-ups, meeting prep, finding a note you know exists, checking a contract). Agents matter because they cut the cost of explaining what you want by about an order of magnitude, so that band becomes delegable.
- Concrete wins: a presentation estimated at 16-18 hours took 90 minutes; a long-postponed personal CRM ("Orbit") was built from Gmail and WhatsApp history and filled with several hundred contacts; a messy Obsidian vault was reorganised under a new taxonomy, though it took three passes to get right.
- It is still rough: 179 unresolved failures in six days, one app failing every time, and about 40% of email drafts still rewritten because they sound machine-written.
- Learning loop: 32 documented corrections turned into 146 learned patterns stored in a SOUL.md file, so mistakes are less likely to repeat. Keeping corrections in a persistent file is the practical form of agent memory.
- He had the agent research how to make agents behave usefully, settle on a Big Five personality spec, and then set its own trait levels from evidence in their past interactions.
- Long-running jobs (overnight runs that report in the morning) and continuity across days are what made it feel like a real agent rather than a chat tool.

## Links

- [Time compression is the new emotional challenge (Exponential View)](https://www.exponentialview.co/i/160854683/6-time-compression-is-the-new-emotional-challenge) — Earlier Exponential View section on the strange feeling when hours of work collapse into minutes. (not read: fetch limit)
- [Big Five personality traits (Wikipedia)](https://en.wikipedia.org/wiki/Big_Five_personality_traits) — The openness, conscientiousness, extraversion, agreeableness and neuroticism model, used here to specify an agent's behaviour. (not read: fetch limit)

## Packages and tools

- [OpenClaw](https://github.com/openclaw/openclaw) — Open-source personal agent framework; here wired to WhatsApp and Claude models on a home Mac Mini · area: ai-llm
- [Obsidian](https://obsidian.md/) — Markdown note app; the agent writes its reports into the vault and keeps it organised · area: utilities
- [Granola](https://www.granola.ai/) — AI meeting-notes app connected as one of the agent's inputs · area: ai-llm

## Worth learning next

- Build a correction log (a SOUL.md or CLAUDE.md style file) for your own coding agent and measure whether repeat mistakes drop.
- Map your own boundary of tedium at work and pick one recurring chore to hand to an agent with a cron-style schedule.

## Source

- Issue on the web: https://www.exponentialview.co/p/the-boundary-of-tedium-has-moved
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19c7f44b0c05d462)
