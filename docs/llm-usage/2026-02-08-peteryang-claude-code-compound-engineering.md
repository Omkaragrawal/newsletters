---
title: "How to Make Claude Code Better Every Time You Use It (Full System) | Kieran Klaassen"
source: "Peter Yang (Behind the Craft)"
date: 2026-02-08
topic: llm-usage
tags: [claude-code, claude-md, agent-skills, subagents, code-review, playwright]
link: "https://creatoreconomy.so/p/how-to-make-claude-code-better-every-time-kieran-klaassen"
gmail_thread: "19c3d936c1bda61b"
---

## Summary

Podcast episode with Kieran Klaassen, a Claude Code power user, walking through his "compound engineering" system: a four-step loop of plan, work, assess and compound that makes the agent better on each project. The episode demos a `/workflows` command for planning, Claude Skills as just-in-time context, having Claude ask clarifying questions first, the Playwright MCP server as an AI QA team, review agents that each take a role (security, architecture, quality), an "LFG" command that chains the whole loop from one prompt, and when to use slash commands, sub-agents or skills. The free email has the chapter list and the first takeaway; the rest is for paid subscribers. Kieran packaged the system as a free Claude Code plugin.

## Key takeaways

- The compound loop: Plan (sub-agents research the codebase, best practices and framework versions in parallel before code is written), Work (the agent asks clarifying questions, then builds and writes tests from the plan), Assess (review agents check security, architecture and quality and triage by priority), Compound (record what was learned in docs the agent reads next time).
- The simplest form of "compound" is one line: tell the agent to add the lesson to `CLAUDE.md`, so the same mistake is not repeated in the next session.
- Load context just in time with skills instead of stuffing everything into the main instructions file.
- Ask the agent to question you before it starts; ambiguity resolved up front saves rework later.
- Drive a real browser with Playwright MCP so the agent can test its own UI changes like a QA engineer.
- Give review agents distinct personas (security reviewer, architect, code-quality reviewer) so each pass looks for a different class of problem.

## Links

- [Compound engineering plugin](https://github.com/everyinc/compound-engineering-plugin) — Kieran's free Claude Code plugin with slash commands for the plan, work, review and compound steps. (not read: fetch limit)
- [Getting started with compounding engineering](https://everyinc.github.io/compound-engineering-plugin/pages/getting-started.html) — The plugin's setup guide. (not read: fetch limit)

## Packages and tools

- [compound-engineering-plugin](https://github.com/everyinc/compound-engineering-plugin) — Claude Code plugin implementing the plan, work, assess, compound loop as slash commands and agents · area: ai-llm
- [Claude Code](https://github.com/anthropics/claude-code) — Anthropic's coding agent the system is built on · area: ai-llm
- [Playwright MCP](https://github.com/microsoft/playwright-mcp) — MCP server that lets an agent drive a browser for QA checks · area: testing
- [Granola](https://www.granola.ai/) — Meeting-notes app with an MCP server (the episode's sponsor) · area: ai-llm

## Worth learning next

- Add a "compound" step to your own agent workflow: after each fixed bug or review comment, write the rule into the repo's agent instructions.
- Set up role-specific review sub-agents (security, architecture) for pull requests on a Node.js service and compare what each catches.

## Source

- Issue on the web: https://creatoreconomy.so/p/how-to-make-claude-code-better-every-time-kieran-klaassen
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19c3d936c1bda61b)
