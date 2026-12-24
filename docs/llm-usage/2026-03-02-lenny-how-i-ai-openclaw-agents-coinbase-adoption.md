---
title: "This week on How I AI: 5 OpenClaw agents run my home, finances, and code & How Coinbase scaled AI to 1,000+ engineers"
source: "Lenny's Newsletter (How I AI)"
date: 2026-03-02
topic: llm-usage
tags: [ai-agents, ai-adoption, coding-agents, agent-security, developer-productivity]
link: "https://www.lennysnewsletter.com/p/this-week-on-how-i-ai-5-openclaw"
gmail_thread: "19caf4eceb6d90a5"
---

## Summary

The weekly How I AI digest covers two episodes hosted by Claire Vo. Jesse Genet runs five specialised OpenClaw agents, each on its own Mac Mini, for homeschooling, family finances, scheduling, development and household operations, managing them like new hires with scoped access and progressive trust. Chintan Turakhia, who leads engineering at Coinbase, explains how a 1,000-plus engineer org became AI-native: a 15-minute "speed run" where 100 engineers shipped 75 PRs, PR review time cut from 150 hours to 15, and internal agents that turn user feedback into shipped changes.

## Key takeaways

- Partition agents by capability so data can't leak across channels: the finance agent reads bank statements but can't send messages, the scheduling agent can text but has no financial data; separate machines enforce that physically.
- Treat each agent like a new hire: its own identity and accounts, limited access at first, a decision log, and more trust only as it proves reliable; never hand it full access to your email.
- Keep a "decisions" file the agents read so settled questions are not reopened; mark final calls explicitly.
- Coinbase's adoption playbook: leaders use the tool themselves for months first, target "soul-sucking" work (unit tests, lint fixes, git chores), run speed runs to break scepticism, and share wins publicly (a "Cursor Wins" channel).
- Measure the whole feedback-to-feature cycle, not lines of code; analysing usage cohorts showed agent-heavy users were about 16x more productive with AI than others, which guided targeted coaching.
- Photos are an underrated agent input: snap a page or a shelf and let the agent produce structured logs, plans or inventories.

## Links

### 5 OpenClaw agents run my home, finances, and code (Jesse Genet)

- [Jesse Genet's 5 OpenClaw agents for homeschooling, app building and physical inventories](https://www.chatprd.ai/how-i-ai/jesse-genets-5-openclaw-agents-for-homeschooling-app-building-and-physical-inventories) — ChatPRD's write-up of the episode's full set of workflows. (not read: fetch limit)
- [Automate homeschool lesson planning and material creation with an AI agent](https://www.chatprd.ai/how-i-ai/workflows/automate-homeschool-lesson-planning-and-material-creation-with-an-ai-agent) — Photographing curriculum books so an agent drafts lesson plans and materials. (not read: fetch limit)
- [Build a custom "slop-free" kids' TV app without coding experience](https://www.chatprd.ai/how-i-ai/workflows/build-a-custom-slop-free-kids-tv-app-without-coding-experience) — How a coding agent built and deployed a curated TV app to a Google TV Streamer over four days. (not read: fetch limit)
- [Create an AI-powered inventory of your physical items](https://www.chatprd.ai/how-i-ai/workflows/create-an-ai-powered-inventory-of-your-physical-items) — Photographing supplies so the agent can reference real objects in its plans. (not read: fetch limit)

### How Coinbase scaled AI to 1,000+ engineers (Chintan Turakhia)

- [Chintan Turakhia's playbook for AI adoption at Coinbase](https://www.chatprd.ai/how-i-ai/playbook-for-ai-engineering-adoption-at-coinbase) — The step-by-step adoption playbook from the episode. (not read: fetch limit)
- [Use ChatGPT to become your own personal wine sommelier](https://www.chatprd.ai/how-i-ai/workflows/use-chatgpt-to-become-your-own-personal-wine-sommelier) — A personal workflow from the episode for picking wines with ChatGPT. (not read: fetch limit)
- [Build an automated user feedback to pull request pipeline](https://www.chatprd.ai/how-i-ai/workflows/build-an-automated-user-feedback-to-pull-request-pipeline) — Turning captured user feedback into agent-written PRs within minutes. (not read: fetch limit)
- [Create a data-driven AI adoption playbook using Cursor](https://www.chatprd.ai/how-i-ai/workflows/create-a-data-driven-ai-adoption-playbook-using-cursor) — Using Cursor to analyse Cursor usage data and segment engineers from inactive to power users. (not read: fetch limit)

## Packages and tools

- [OpenClaw](https://github.com/openclaw/openclaw) — Self-hosted personal AI agent platform used to run the five home agents · area: ai-llm
- [Cursor](https://cursor.com) — AI code editor at the centre of Coinbase's adoption push · area: ai-llm
- [Obsidian](https://obsidian.md) — Markdown notes app holding the shared decisions file the agents read · area: utilities

## Worth learning next

- Least-privilege design for agents: separate credentials, tool scopes and outbound channels per agent.
- Measuring AI adoption on a team: cycle time from feedback to deploy and PR review time, rather than lines generated.

## Source

- Issue on the web: https://www.lennysnewsletter.com/p/this-week-on-how-i-ai-5-openclaw
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19caf4eceb6d90a5)
