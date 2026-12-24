---
title: "This CPO Uses Claude Code to Run his Entire Work Life | Dave Killeen, Field CPO @ Pendo"
source: "Product Growth (Aakash Gupta)"
date: 2026-03-12
topic: llm-usage
tags: [claude-code, mcp, agent-skills, hooks, personal-os, claude-md]
link: "https://www.news.aakashg.com/p/dave-killeen-podcast"
gmail_thread: "19cde4fa586b24a3"
---

## Summary

Podcast plus written guide on how Dave Killeen, a long-time product leader, runs his daily planning, meeting prep, account tracking and career planning from a Claude Code "operating system" made of markdown files, slash-command skills, MCP servers and hooks. A single daily-plan command checks that its intel digests ran, pulls calendar, goals, tasks and CRM data through MCP, and writes one page with three priorities and drafted messages. The guide explains when to use a skill, an MCP server or a hook, how entity files (people, projects, companies) compound context over time, and how his open source system, Dex, can be set up.

## Key takeaways

- Pick the building block by how deterministic it must be: skills (plain-English instruction files) for loose tasks that benefit from judgement, MCP servers for integrations that must behave the same way every run, hooks for injecting context automatically.
- A session-start hook that loads weekly priorities, goals, working preferences and a "mistakes" file means the agent never starts cold and the same error isn't repeated.
- Store knowledge as living markdown entity pages (person, project, company) and append new facts from transcripts to every related page, so later questions draw on months of context.
- Keep CLAUDE.md short and use it as a map into deeper files ("progressive disclosure") instead of one giant context file.
- Connecting a tool can be as simple as handing Claude the API, CLI or MCP docs and a key and asking it to build the server, then asking what new use cases the API allows.
- Give the agent the goal, not the route: describe where you want to end up and let it choose the path; voice dictation makes this faster.

## Links

- [Dex (GitHub)](https://github.com/davekilleen/dex) — Killeen's open source Claude Code personal operating system; clone it and run /setup to scaffold it around your role and goals. (not read: fetch limit)
- Claude Cowork and Code setup guide — Earlier Product Growth guide to setting up Claude Code and Cowork; only a tracking link was in the email. (not read: fetch limit)
- How to use Claude Code like a pro — Earlier Product Growth piece on Claude Code workflows; tracking link only. (not read: fetch limit)
- My Claude Code PM OS — The author's own PM operating system template for Claude Code; tracking link only. (not read: fetch limit)
- Related podcasts with Carl Vellotti, Rachel Wolan and Frank Lee on Claude Code and MCP workflows — tracking links only. (not read: fetch limit)

## Packages and tools

- [Dex](https://github.com/davekilleen/dex) — Open source Claude Code "AI chief of staff" with skills, MCP servers and hooks for planning and career tracking · area: ai-llm
- [Claude Code](https://claude.com/product/claude-code) — Terminal and desktop agent; hooks are the main reason given to move from Cursor to it · area: ai-llm
- [Granola](https://www.granola.ai) — Meeting notes app whose transcripts feed the system's entity pages · area: ai-llm
- [Phantom Buster](https://phantombuster.com) — Automation used to pull LinkedIn data into the daily intel digests · area: utilities
- [Ghostty](https://ghostty.org) — Terminal emulator recommended on macOS for running Claude Code · area: cli-terminal
- [Wispr Flow](https://wisprflow.ai) — Voice dictation used to talk to the agent instead of typing · area: utilities
- [Cursor](https://cursor.com) — Suggested as a gentler starting point before moving to the terminal · area: ai-llm

## Worth learning next

- Claude Code hooks (SessionStart, PreToolUse) and how to inject project context into every session.
- Writing a small MCP server in Node.js for a tool you use daily, with strict input and output schemas.

## Source

- Issue on the web: https://www.news.aakashg.com/p/dave-killeen-podcast
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19cde4fa586b24a3)
