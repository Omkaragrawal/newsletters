---
title: "PM's Guide to Claude - When to use Chat vs Cowork vs Code, with Pawel Huryn"
source: "Product Growth (Aakash Gupta)"
date: 2026-05-15
topic: llm-usage
tags: [claude-code, claude-cowork, claude-md, agent-skills, context-engineering, n8n]
link: "https://www.news.aakashg.com/p/ai-pms-guide-to-claude"
gmail_thread: "19e289c1136afebf"
---

## Summary

A podcast write-up with Pawel Huryn on how a product manager should split work across Claude Chat, Cowork, Claude Code and the remote surfaces (Dispatch, web sessions). It argues chat is a dead end for serious work, then covers a Cowork power setup (skills, MCP connectors in draft-only mode, slash-invoked strategy skills), what Claude Code adds (explorer view, hooks, subagents, per-project MCP credentials), a self-improving knowledge system built around a small "router" CLAUDE.md, and running work from a phone. It closes with when to use an agent versus a deterministic workflow engine like n8n.

## Key takeaways

- Keep CLAUDE.md as a router: project description, folder map, who you are, and pointers to domain knowledge files; move style rules, examples, platform rules and metrics into separate files the agent loads only when relevant.
- A three-line self-improving loop works for any domain: before a task, read that domain's rules and hypotheses; apply confirmed rules by default; after feedback, update rules and hypotheses.
- Track knowledge as rules (confirmed across enough data), hypotheses (with evidence counts, promotable or demotable) and rejected patterns (kept so dead ideas aren't retested).
- Marketplace skills are baselines: use one on a real task, give Claude the specific failure, have it rewrite the skill from first principles, and repeat five or six times.
- Agent instructions are suggestions, not guarantees: use Claude Code for personal automation with a human in the loop, and a workflow engine (n8n or code) for production automation that needs retries, access control and deterministic paths.
- Claude Code over Cowork when the system passes ~20-50 files, or when you need hooks, subagents and project-scoped MCP credentials (Cowork connections are global).
- Connect Gmail and Slack in draft-only mode so the agent proposes and you approve; it learns your voice from your edits.
- Put the whole personal "OS" (CLAUDE.md, skills, knowledge) in a GitHub repo so web sessions and mobile dispatch reach the same system with the laptop offline.

## Links

### Earlier episodes and guides

- [How to do product discovery right](https://www.news.aakashg.com/p/how-to-do-product-discovery-right) — Pawel's earlier episode on product discovery. (not read: fetch limit)
- [AI PM episode (YouTube)](https://www.youtube.com/watch?v=IfW1FMDkw4k) — Pawel's earlier episode on becoming an AI PM. (not read: failed)
- [n8n masterclass (YouTube)](https://www.youtube.com/watch?v=Kj3KVV5yghc) — Pawel's earlier n8n automation episode. (not read: failed)
- [10 laws of Claude skills](https://www.news.aakashg.com/p/10-laws-claude-skills) — Aakash's guide arguing skills replace prompts, with progressive disclosure explained. (not read: fetch limit)
- [How to improve a skill](https://www.news.aakashg.com/i/197014736/3-how-to-improve-a-skill) — Section of that guide with a skill that improves other skills from failures. (not read: fetch limit)
- [PM OS with Mike Bal](https://www.news.aakashg.com/p/mike-bal-podcast) — Episode on building a PM operating system from MCP connections. (not read: fetch limit)
- [AI stack for PMs](https://www.news.aakashg.com/p/ai-stack-pm) — Aakash's rundown of analytics and other AI tools for PMs. (not read: fetch limit)
- [AI-drafted email with MCP](https://www.news.aakashg.com/p/ai-draft-email-mcp) — The draft-then-approve email workflow this episode extends. (not read: fetch limit)
- [Build your PM operating system](https://www.news.aakashg.com/p/pm-os) — Guide to a file-based personal operating system for PM work. (not read: fetch limit)
- [How to use Claude Code like a pro](https://www.news.aakashg.com/p/how-to-use-claude-code-like-a-pro) — Full Claude Code setup guide for PMs, including GitHub sync. (not read: fetch limit)
- [Claude Code team OS](https://www.news.aakashg.com/p/claude-code-team-os) — The team operating system pattern built on Claude Code. (not read: fetch limit)
- [Context engineering](https://www.news.aakashg.com/p/context-engineering) — Aakash's guide to feeding agents the right information at the right time. (not read: fetch limit)
- [Karpathy's second brain for PMs](https://www.news.aakashg.com/p/pm-karpathy-second-brain) — Piece on Karpathy's LLM-built personal wiki, which this episode inverts into a knowledge base for agents. (not read: fetch limit)
- [AI product strategy 2026](https://www.news.aakashg.com/p/ai-product-strategy-2026) — Product strategy frameworks referenced for strategy knowledge files. (not read: fetch limit)
- [Anthropic Q1 features](https://www.news.aakashg.com/p/anthropic-q1-features) — Rundown of Anthropic's remote surfaces: web sessions, remote control, Dispatch and Channels. (not read: fetch limit)
- [You should build a PM GitHub](https://www.news.aakashg.com/p/you-should-build-a-pm-github) — Why PMs should keep their work system in a GitHub repo. (not read: fetch limit)
- [How to become a builder PM](https://www.news.aakashg.com/p/how-to-become-a-builder-pm) — Guide referenced in the n8n discussion. (not read: fetch limit)
- [Pawel Huryn podcast 2](https://www.news.aakashg.com/p/pawel-huryn-podcast2) — Earlier episode on n8n as a production workflow engine. (not read: fetch limit)
- [PM guide to shipping to production](https://www.news.aakashg.com/p/pm-guide-ship-production) — On the gap between PMs who demo and PMs who ship. (not read: fetch limit)
- [How to become an AI PM](https://www.news.aakashg.com/p/how-to-become-an-ai-pm) — Explains the "P-shaped" broad-skills PM profile. (not read: fetch limit)
- [Episode transcript](https://www.aakashg.com/ai-pms-guide-to-claude/) — Full transcript of this episode. (not read: fetch limit)
- [Claude Code team OS with Hannah Stullberg](https://www.news.aakashg.com/p/team-os-cc) — Related episode on a team OS in Claude Code. (not read: fetch limit)
- [Claude Code PM OS with Carl Vellotti (Spotify)](https://open.spotify.com/episode/3dr6Xqq9YbyhSIT9vih3nv) — Related episode on a PM OS in Claude Code. (not read: failed)
- [The complete Claude Cowork guide](https://www.news.aakashg.com/p/you-should-be-using-claude-cowork) — Aakash's full guide to Cowork. (not read: fetch limit)

### Pawel Huryn's resources

- [Product Compass](https://www.productcompass.pm/) — Pawel's newsletter, source of his Claude Code-built infographics. (not read: fetch limit)
- [Anthropic shipped 74 Claude releases in 52 days (LinkedIn)](https://www.linkedin.com/posts/pawel-huryn_anthropic-shipped-74-claude-releases-in-52-share-7442194490833940480-sGXB/) — Pawel's release-tracker infographic. (not read: failed)

## Packages and tools

- [pm-skills](https://github.com/phuryn/pm-skills) — Pawel Huryn's marketplace of PM plugins and skills for Claude (11k+ stars), including product discovery and product strategy plugins. · area: ai-llm
- [Claude Code](https://www.npmjs.com/package/@anthropic-ai/claude-code) — Anthropic's coding agent CLI with hooks, subagents and per-project MCP config. · area: ai-llm
- [n8n](https://github.com/n8n-io/n8n) — Workflow automation engine recommended for deterministic production automations. · area: devops-infra

## Worth learning next

- Refactor a project CLAUDE.md into a router plus domain knowledge files and measure context saved.
- Where to draw the line between agent-run steps and deterministic code (retries, access control) in a Node.js service.
- Project-scoped MCP credentials and draft-only connector modes as a security baseline for agents.

## Source

- Issue on the web: https://www.news.aakashg.com/p/ai-pms-guide-to-claude
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19e289c1136afebf)
