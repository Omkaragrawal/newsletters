---
title: "How Srini Raghavan helped $3.4B SaaS Giant Freshworks Embrace the AI PDLC"
source: "Product Growth (Aakash Gupta)"
date: 2026-08-25
topic: engineering-career
tags: [ai-native, product-management, agent-harness, cursor, ai-productivity, ai-native-teams]
link: "https://www.news.aakashg.com/p/srini-raghavan-podcast"
gmail_thread: "1a03611f0b243a25"
---

## Summary

Podcast write-up with Srini Raghavan, former Chief Product Officer at Freshworks, on how the company went from a six-month release process to two-week releases with an AI-assisted product development lifecycle (PDLC). The base was "data first": a design system agents can parse, written coding standards and a single repo, wrapped into an internal knowledge and context hub called Prism plus a library of shared skills, rules, commands and agents. On top sits a Cursor-based harness, started with one slash command, that walks a feature through 12 phases from idea brief to prototype and QA, querying the company's data lake for evidence and running an automated "CPO check" on the PRD. The last part argues that PM, designer and engineer titles are merging into a single "product builder" role.

## Key takeaways

- Be data first before AI first: agents need a machine-readable design system, explicit coding standards and one source-of-truth repo, or they hallucinate at scale (Freshworks serves about 300 million end users).
- The AI PDLC is the usual discovery-to-release lifecycle with two changes: a governed agent inside every phase, and an evals phase at the end; that is what cut releases from 6 months to 2 weeks.
- A harness can be model-agnostic: Freshworks built it in Cursor and the demo ran on Grok models, chosen for speed (most steps took 10 to 15 seconds).
- Good agent prompts ask PM questions back (drill-down depth, primary persona, six-month success) and back the PRD with SQL against real usage data (4,358 active ITSM accounts in the demo).
- Encode the reviewer: a final "CPO check" step reviews the PRD the way the product head would, before it goes to Figma Make for a prototype on the real design system.
- Team shape changed from 1 PM and 1 designer per 10 to 20 engineers to roughly 1 PM per engineer, with some teams having no dedicated designer; the person running the whole line also owns the business result.
- Weak spots remain: the prototyping tool skipped some design-system components, which is where humans still step in.

## Links

- [Episode on YouTube](https://www.youtube.com/watch?v=eAWJh-jRBAQ) — Full 65-minute conversation with the live Cursor harness demo. (not read: failed)
- [The Growth Podcast on Apple Podcasts](https://podcasts.apple.com/in/podcast/the-growth-podcast/id1763555775) — Audio version of the show. (not read: fetch limit)
- [The Growth Podcast on Spotify](https://open.spotify.com/show/7vVEMqCSKb7I7xPk8xZtg5) — Audio version of the show. (not read: failed)
- [Freshworks 2026 financial analyst presentation](https://s21.q4cdn.com/987526491/files/doc_events/2026/May/14/Refresh-2026-Financial-Analyst-Session-Presentation.pdf) — Investor deck the issue cites for Freshworks' roughly $960M 2026 revenue. (not read: fetch limit)
- [AI agents for PMs](https://www.news.aakashg.com/p/ai-agents-pms) — Earlier guide the issue links for what a governed agent inside each lifecycle phase looks like. (not read: fetch limit)
- [AI evals](https://www.news.aakashg.com/p/ai-evals) — Earlier guide on evaluating AI features, linked for the PDLC's final evals phase. (not read: fetch limit)
- [How Cursor grows](https://www.news.aakashg.com/p/how-cursor-grows) — Earlier deep dive on Cursor, the editor the harness runs in. (not read: fetch limit)
- [Grok bot](https://www.aibyaakash.com/p/grok-bot) — Post on Grok models, which the demo used for speed. (not read: fetch limit)
- [AI prototyping tutorial](https://www.news.aakashg.com/p/ai-prototyping-tutorial) — Earlier tutorial on turning a PRD into a working prototype. (not read: fetch limit)
- [AI PRDs](https://www.news.aakashg.com/p/ai-prd) — Earlier piece on writing PRDs with AI, linked where the PM role hands off specs. (not read: fetch limit)
- [Roadmap to become a builder PM](https://app.notion.com/p/Roadmap-to-Become-a-Builder-PM-3c680214aa4a812288d3c125785d0d78) — The step-by-step roadmap from the issue for moving from PM to product builder, ending with owning revenue. (not read: fetch limit)
- [Srini Raghavan's deck](https://docs.google.com/presentation/d/1yj3VI8w3OIGEdF9dWYOj-5KpnU2_KrJd/edit) — Slides he shared on the AI PDLC and Prism. (not read: fetch limit)
- [Rachel Wolan episode](https://www.youtube.com/watch?v=82zF4BUqxkA) — Another CPO on becoming AI native. (not read: failed)
- [Jiaona Zhang episode](https://open.spotify.com/episode/3v9oIMNCgQaEhEUKLyBKLd) — Another CPO conversation on AI-native product teams. (not read: failed)
- [How to become a builder PM (Mahesh Yadav)](https://www.news.aakashg.com/p/how-to-become-a-builder-pm) — Earlier episode on the builder PM path. (not read: fetch limit)
- [Codex PM guide](https://www.news.aakashg.com/p/codex-pm-guide) — Guide to OpenAI's Codex as a coding harness for PMs. (not read: fetch limit)
- [Claude Code for non-technical PMs](https://www.news.aakashg.com/p/claude-code-non-technical-pms) — Guide to Claude Code as an alternative harness. (not read: fetch limit)

## Packages and tools

- [Cursor](https://cursor.com) — AI code editor; Freshworks built its 12-phase PDLC harness on it with slash commands. · area: ai-llm
- [Grok](https://x.ai/grok) — xAI's models, used in the demo for fast agent steps. · area: ai-llm
- [Figma Make](https://www.figma.com/make/) — Figma's prompt-to-prototype tool, fed the PRD and the design system. · area: frontend-ui
- [Databricks](https://www.databricks.com) — Data lake platform holding usage data the agent queried with SQL. · area: databases-orms

## Worth learning next

- Build a small agent harness of your own: slash commands, rules files and skills in a repo, with an evals step before merge.
- Make your codebase agent-readable: written standards, an architecture doc and a single source of truth.
- How agents can safely query production analytics (read-only roles, row limits, audit logs).

## Source

- Issue on the web: https://www.news.aakashg.com/p/srini-raghavan-podcast
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a03611f0b243a25)
