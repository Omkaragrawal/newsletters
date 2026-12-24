---
title: "How to Build for AI Agents and a Claude Code Second Brain in 25 Min | Ryan Wiggins"
source: "Behind the Craft (Peter Yang)"
date: 2026-04-22
topic: llm-usage
tags: [claude-code, knowledge-management, mcp, hooks, personal-os]
link: "https://creatoreconomy.so/p/how-to-build-for-ai-agents-and-a-claude-code-second-brain"
gmail_thread: "19db582149394df5"
---

## Summary

Peter Yang talks with Ryan Wiggins, VP of Product at Mercury, about making a product agent-ready (APIs and MCP servers as the primary interface, MCP versus CLI, whether MCP use eats into app usage), his Claude Code "second brain" built on five years of work history, and what Mercury's customer data suggests about startups moving between OpenAI and Anthropic. The written takeaways in the email focus on the five-phase second-brain setup, with the start of a long setup prompt; the rest is in the episode and the full post.

## Key takeaways

- Second brain in five phases: (1) have Claude interview you and write a `me.md` profile (role, goals, working style, growth edges); (2) put key docs (specs, retros, reviews) in a local folder and index them with QMD vector search; (3) have Claude distil summary files such as `strategic-context.md` and `personal-growth.md`; (4) add a Claude Code hook that injects relevant context into every prompt; (5) add a `/learn` skill that updates `CLAUDE.md` after each session, plus cron jobs for morning briefs and monthly retros.
- Build the setup interactively and confirm each phase works before the next; the profile interview should be 5 to 7 conversational questions rather than a form.
- For agents, APIs and MCP servers become the main way customers use a product, so "agent-ready" means a complete, well-described API surface, with a choice between MCP and CLI depending on how agents will call it.
- He uses the system to set team priorities, make decisions and get coaching after meetings, and credits it with roughly doubling his output as a product leader.

## Links

- The episode (YouTube, Apple, Spotify), chapter timestamps, Ryan's profile, Mercury and the QMD link were tracking redirects only and could not be resolved. (not read: failed)

## Packages and tools

- [qmd](https://github.com/tobi/qmd) — Local search engine for Markdown notes (by Shopify's CEO) used as the second brain's retrieval layer. · area: ai-llm
- [Claude Code](https://github.com/anthropics/claude-code) — Coding agent used as the personal OS, with hooks for context injection and a custom `/learn` skill. · area: ai-llm

## Worth learning next

- Claude Code hooks (for example a prompt-submit hook) to inject project or personal context automatically.
- Designing an API plus MCP surface for a backend product so agents can use it directly.

## Source

- Issue on the web: https://creatoreconomy.so/p/how-to-build-for-ai-agents-and-a-claude-code-second-brain
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19db582149394df5)
