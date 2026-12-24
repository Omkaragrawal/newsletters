---
title: "How to Turn Claude Code into an Operating System with Carl Vellotti"
source: "Aakash Gupta (Product Growth)"
date: 2026-03-31
topic: llm-usage
tags: [claude-code, context-engineering, subagents, agent-skills, claude-md, hooks]
link: "https://www.news.aakashg.com/p/carl-vellotti-3"
gmail_thread: "19d406d7c88a356f"
---

## Summary

Third episode with Carl Vellotti plus a step-by-step written guide to using Claude Code as a personal "operating system" rather than a chatbot. It covers forking a starter workspace, writing a CLAUDE.md that compounds over time, a folder structure of knowledge, people and project files, measuring and protecting context (sub-agents, CLIs over MCPs), three tiers of skills including self-checking and hook-triggered ones, Jupyter notebooks for verifiable data work, and a daily standup loop.

## Key takeaways

- Sub-agents keep the main session clean: a research task took context from 16% to 25% inline but only to 16.5% when delegated (the sub-agent's 10 tool calls and ~30k tokens stayed outside).
- 10-16% of context is gone before your first message (system prompt ~2%, each MCP server adds permanent overhead ~8%+, agents ~4%); prefer CLIs (gh, Vercel, Firecrawl) which cost zero context, then APIs, with MCP as last resort.
- Treat CLAUDE.md as a living file loaded on every message: add a rule each time Claude makes a mistake so the same error never repeats; start with CLAUDE.md + GOALS.md for most of the value.
- Separate workflows (how to make something), templates (what output looks like), cross-project knowledge and per-project research; per-stakeholder "people files" updated after meetings make drafts specific.
- Skills auto-invoke unreliably; a `user_prompt_submit` hook that keyword-matches the message against skills triggers them with no permanent context cost.
- Give skills tools to check their own output (e.g. Puppeteer screenshots for slides) and ask Claude to re-check against the skill's instructions: a builder-validator pattern.
- For numbers you must defend, have Claude do analysis in a Jupyter notebook so every query and result is inspectable.

## Links

- [carlvellotti/carls-product-os](https://github.com/carlvellotti/carls-product-os) — Carl's free starter workspace with a BLANK-OS folder to fill in and an EXAMPLE-OS showing a populated system. (not read: fetch limit)
- [aakashg/pm-claude-code-setup](https://github.com/aakashg/pm-claude-code-setup) — Aakash's paid PM operating system repo with 41 skills, 7 sub-agents and his iterated CLAUDE.md. (not read: fetch limit)
- [Claude Code for PMs course](https://ccforpms.com/) — Carl's free course that teaches Claude Code from inside Claude Code. (not read: fetch limit)
- [Earlier note: Claude Code lessons with Carl Vellotti](../llm-usage/2026-01-13-aakashgupta-claude-code-lessons-carl-vellotti.md) — The previous episode in this series, already in this knowledge base.

## Packages and tools

- [Claude Code](https://docs.anthropic.com/en/docs/claude-code/overview) — Coding agent used as the base of the operating system, with skills, hooks, sub-agents and the AskUserQuestion tool · area: ai-llm
- [GitHub CLI (gh)](https://github.com/cli/cli) — Recommended over a GitHub MCP for PRs and issues at zero context cost · area: cli-terminal
- [Vercel CLI](https://www.npmjs.com/package/vercel) — Deploys, logs and env vars from inside Claude Code · area: devops-infra
- [Firecrawl CLI](https://github.com/mendableai/firecrawl) — Clean web scraping to markdown, installed as a CLI instead of an MCP · area: ai-llm
- [Tavily](https://tavily.com/) — Search API used in the web research skill instead of default web search · area: ai-llm
- [Puppeteer](https://www.npmjs.com/package/puppeteer) — Headless Chrome used by the slides skill to screenshot and check its own HTML output · area: testing
- [Jupyter](https://jupyter.org/) — Notebooks for analysis whose every step can be verified · area: utilities
- [Granola](https://www.granola.ai/) — Meeting transcription tool feeding people files via MCP · area: ai-llm

## Worth learning next

- Write a `user_prompt_submit` hook that routes prompts to skills, to learn how Claude Code hooks work.
- Audit your enabled MCP servers with `/context` and replace any that have a CLI equivalent.

## Source

- Issue on the web: https://www.news.aakashg.com/p/carl-vellotti-3
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19d406d7c88a356f)
