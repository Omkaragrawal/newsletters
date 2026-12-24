---
title: "Claude Code v2.1 is insane: AI Update #9"
source: "Product Growth (Aakash Gupta)"
date: 2026-01-09
topic: llm-usage
tags: [claude-code, agent-skills, subagents, browser-automation, ai-news]
link: "https://www.news.aakashg.com/p/claude-code-v21-is-insane-ai-update"
gmail_thread: "19b9f9e799ac0e0f"
---

## Summary

Aakash's weekly AI update leads with a practical tour of Claude Code's late-2025 releases: the Chrome extension on all paid plans, delegating tasks from Slack, mobile and web access, organisation-wide skills plus Agent Skills as an open standard, and CLI features such as context-forked skills, a bash subagent, skills hot reload and per-subagent hooks. It then shows five workflows built on CLAUDE.md and skills (research synthesis, competitive briefs, a "personal OS", PRD gap checks, weekly planning). Around that sit news (Nvidia's license-and-hire deal with Groq, Vera Rubin chips, memory price spikes, ChatGPT Health, xAI and Anthropic funding) and notes from a PM fireside chat.

## Key takeaways

- `context_fork: true` in a skill runs it in a subagent with its own token budget and returns only a summary, so heavy skills (bulk file reading, research) barely grow the main session's context; an `agent:` field picks which specialised subagent runs it.
- Give subagents their own hooks to enforce roles: a deploy agent that checks deploy rules, a research agent blocked from writing files, a test agent that surfaces failures.
- `claude --chrome` links Claude Code to the browser: build in the terminal, then let it open the page, read console errors and DOM state, and fix the code. It reuses your logged-in sessions, so keep it away from payments and sensitive data (prompt injection risk).
- When delegating from Slack, be specific (files, functions, error text), name the repo, define done (tests? docs? a PR?) and reply in threads so the agent gets full context.
- Treat every repeated Claude mistake as a new CLAUDE.md rule; checklists in CLAUDE.md (PRD review, competitive analysis format) make outputs consistent across sessions.
- Groq's SRAM-based inference chips have about 80 TB/s on-chip bandwidth vs roughly 8 TB/s for HBM setups, which is why it felt instant; Nvidia licensed the tech and hired the leaders instead of acquiring the company, the same playbook as Microsoft–Inflection and Google–Windsurf.
- Career framing from the fireside chat: optimise for learning early (startups give scope), earning later (big-company equity); earn credibility before pushing vision; introduce new practices incrementally.

## Links

### Top news

- [Nvidia's moat](https://www.news.aakashg.com/p/nvidia-moat) — Earlier Aakash post on Nvidia's hardware (Blackwell) and CUDA ecosystem advantage versus AMD, Big Tech and startups; full analysis paywalled.
- [Groq](https://groq.com/) — The inference-chip company whose founders and key engineers joined Nvidia under a non-exclusive licensing deal while GroqCloud keeps running. (not read: failed)
- [Nvidia–Groq licensing deal (CNBC)](https://www.cnbc.com/2024/12/24/nvidia-groq-licensing-deal.html) — Source for the reported $20 billion figure, which neither company confirmed. (not read: failed)

### News

- [Nvidia Vera Rubin announcement (X post)](https://x.com/aakashgupta/status/2008765828272189586) — Aakash's thread on six new chips in the Vera Rubin release, with one GPU claimed at 5x Blackwell. (not read: failed)
- [Sandisk and the storage bottleneck (X post)](https://x.com/aakashgupta/status/2008634850937585886) — Sandisk's climb from $5.6B to $40B in 10 months and a 60% November jump in NAND prices as hyperscalers lock in memory through 2027. (not read: failed)
- [ChatGPT Health](https://openai.com/chatgpt-health) — OpenAI's dedicated health space that connects medical records, Apple Health and Peloton; the issue says 40M+ people ask ChatGPT health questions daily. (not read: failed)
- [Samsung Q4 profit (Reuters)](https://www.reuters.com/technology/samsung-q4-profit/) — Expected $11.7B quarterly operating profit, the highest since 2018, as DDR5 prices rose 314% year on year. (not read: failed)
- [Ford AI assistant and next-gen BlueCruise (TechCrunch)](https://techcrunch.com/2026/01/07/ford-has-an-ai-assistant-and-new-hands-free-bluecruise-tech-on-the-way/) — CES 2026: an assistant in Ford's app in early 2026 and in vehicles in 2027, on Google Cloud with off-the-shelf LLMs, plus a BlueCruise system 30% cheaper to build in 2027 aiming at eyes-off driving by 2028.

### Resources and market

- [The modern AI PM in the age of agents (X post)](https://x.com/Saboo_Shubham_/status/2008742211194913117) — Thread on how the PM role changes with agents. (not read: failed)
- [Consumer AI predictions (X post)](https://x.com/ekuyda/status/2008611849189945662) — Predictions thread on consumer AI. (not read: failed)
- [How to code with agents without being technical (X post)](https://x.com/bentossell/status/2006352820140749073) — Thread for non-engineers working with coding agents. (not read: failed)
- [How Boris Cherny uses Claude Code (X post)](https://x.com/bcherny/status/2007179832300581177) — The Claude Code creator's own setup and habits. (not read: failed)
- [xAI Series E](https://x.ai/news/series-e) — xAI's $20B Series E at a reported $240B valuation, upsized from $15B. (not read: failed)
- [Anthropic reportedly raising $10B at $350B (TechCrunch)](https://techcrunch.com/2026/01/07/anthropic-reportedly-raising-10b-at-350b-valuation/) — Round led by Coatue and GIC per the WSJ, nearly doubling the $183B Series F valuation from three months earlier.

### Deep dive: Claude Code

- [How to Use Claude Code Like a Pro](https://www.news.aakashg.com/p/how-to-use-claude-code-like-a-pro) — Standalone version of this deep dive with a six-step path to building with AI; paywalled beyond the intro. (not read: paywall)
- [AI agents for PMs](https://www.news.aakashg.com/p/ai-agents-pms) — Guide with Vikash Rungta to agent concepts, a four-category taxonomy of agent tools and five no-code agents PMs can build; the build tutorials are paywalled.
- [My experience with Claude Code 2.0 and how to get better at using coding agents](https://sankalp.bearblog.dev/my-experience-with-claude-code-20-and-how-to-get-better-at-using-coding-agents/) — Use agents often and build domain knowledge to steer them; manage context actively since effective context shrinks well before the limit (`/context`, compact or hand off before complex work, have the main agent read key files itself); lean on commands, CLAUDE.md, checkpoints, skills and hooks, and try a second model for review.
- [Claude announcement post (X)](https://x.com/claudeai/status/2001748044434543082) — Anthropic post linked from the deep dive's list of recent Claude releases. (not read: failed)
- [Claude Code is coming to Slack (TechCrunch)](https://techcrunch.com/2025/12/08/claude-code-is-coming-to-slack-and-thats-a-bigger-deal-than-it-sounds/) — Beta that starts a full coding session when you tag @Claude in a thread, part of coding tools moving from IDEs into team chat (Cursor and Copilot already do similar).
- [Anthropic brings Claude Code to iOS and the web (Engadget)](https://www.engadget.com/ai/anthropic-brings-claude-code-to-ios-and-the-web-180023611.html) — Web access for Pro and Max and an iOS preview; cloud sessions share the same rate limits as other Claude Code use.
- [claude-code-app](https://github.com/9cat/claude-code-app) — MIT-licensed, work-in-progress Flutter app for driving Claude Code from a phone over SSH to Docker-based dev environments, given as the Android workaround.
- [Claude Code on the web](https://claude.ai/code) — Browser entry point for cloud Claude Code sessions.
- [Claude Skills tutorial](https://www.news.aakashg.com/p/claude-skills-tutorial) — Earlier update explaining how reusable skills keep outputs consistent and reduce context loss, with steps to enable and create them.
- [Steal 6 of my Claude Skills](https://www.news.aakashg.com/p/steal-6-of-my-claude-skills) — Six shared skills: LinkedIn post writer, prompt engineer, agent workflow, idea validator, PRD writer and product designer.
- [Research synthesis workflow (X post)](https://x.com/aakashgupta/status/2008323156780736669) — Aakash's post linked from the workflows section. (not read: failed)
- [PersonalOS](https://github.com/amanaiproduct/personal-os) — Local task-management framework run by an AI assistant: dump notes into a backlog file and it turns them into goal-ranked tasks, with optional dedupe, knowledge base and MCP server.
- [PRD guide](https://www.news.aakashg.com/p/product-requirements-documents-prds) — Modern guide to PRDs, tracing their history and critiquing an Airbnb PRD; templates and steps are paywalled.
- [Sunday brain-dump planning prompt (X post)](https://x.com/RohunJauhar/status/2008257324624834619) — A founder's prompt for turning a weekly brain dump into a structured week, meant to be saved as a slash command. (not read: failed)

### PM fireside chat

- [Marty Cagan episode (Spotify)](https://open.spotify.com/episode/6KcmM7ffunOulRhXC5DIKC) — Podcast episode referenced for Cagan's product-vision thinking. (not read: failed)
- [Advanced techniques for continuous discovery](https://www.news.aakashg.com/p/advanced-techniques-continuous-discovery) — Builds on Teresa Torres's habits of ongoing customer research beside delivery; the three pillars and ten techniques are paywalled.

## Packages and tools

- [Claude Code](https://claude.com/product/claude-code) — v2.1-era features: Chrome integration (`claude --chrome`), Slack delegation, mobile/web sessions, async subagents, faster compaction, session naming, plugin marketplace, skills hot reload and per-subagent hooks. · area: ai-llm
- [Agent Skills](https://www.news.aakashg.com/p/claude-skills-tutorial) — Reusable instruction bundles, now an open standard also adopted for Codex CLI and ChatGPT, with org-level provisioning and a partner directory. · area: ai-llm
- [PersonalOS](https://github.com/amanaiproduct/personal-os) — AI-run local task system template used for weekly planning. · area: utilities
- [claude-code-app](https://github.com/9cat/claude-code-app) — Flutter mobile client for Claude Code over SSH (work in progress). · area: ai-llm
- [2-b.ai](https://2-b.ai/) — Turns highlights into tasks that AI plans and completes (from the New Tools list). · area: ai-llm
- [PostSyncer](https://postsyncer.com/) — Publish and reply across 10+ social platforms at once. · area: utilities
- [Lightfield](https://lightfield.ai/) — AI-native CRM. · area: ai-llm

## Worth learning next

- Claude Code skills with `context_fork` and dedicated subagents with hooks for a Node.js repo (test runner agent, read-only research agent).
- Groq/SRAM vs HBM inference trade-offs at an explainer level, to judge inference provider choices for latency-sensitive features.

## Source

- Issue on the web: https://www.news.aakashg.com/p/claude-code-v21-is-insane-ai-update
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19b9f9e799ac0e0f)
