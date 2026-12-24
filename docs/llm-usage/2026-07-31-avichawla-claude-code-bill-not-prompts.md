---
title: "Why 86% of Claude Code Bill Has Nothing to Do With Your Prompts"
source: "Daily Dose of Data Science"
date: 2026-07-31
topic: llm-usage
tags: [claude-code, agent-costs, token-costs, prompt-caching, mcp, claude-md]
link: "https://blog.dailydoseofds.com/p/why-86-of-claude-code-bill-has-nothing"
gmail_thread: "19fb535dbd5913c8"
---

## Summary

A sponsored breakdown (by Comet, maker of Opik) of where Claude Code tokens go. Tracing a 45-person team over 30 days, only 14% of input tokens were the developers' own prompts; the rest was replayed context: static system prompt and tool definitions, skills and CLAUDE.md, MCP schemas, tool results, prior assistant turns and thinking. Prompt caching cuts the price of replayed tokens to about a tenth but not their volume. The post walks through why built-in tools (/cost, /context, the console) don't attribute spend, pitches Opik Cost Intelligence as a proxy that does, and ends with a 15-minute self-audit.

## Key takeaways

- Every Claude Code turn is a fresh API call that replays the whole session, so prior assistant context took 30-45% of input spend, and 78% of that was replayed tool_use results (file reads, grep, bash output), not chat text.
- MCP schemas load on every turn: 10 servers with 50 tools can cost up to about 16,000 tokens per turn before any work. Remove servers you haven't used in two weeks (~/.claude.json and .mcp.json).
- Keep CLAUDE.md under about 200 lines with only invariants (build commands, architecture, hard rules) and move the rest into on-demand skills; files of 5,000-10,000 tokens are common and paid on every message.
- Medium thinking effort reportedly gives the same SWE-bench completion rate with 76% fewer output tokens than high; thinking can be up to about 40% of output spend.
- Sonnet costs about 0.6x Opus per tier; defaulting routine work to Sonnet was estimated to save 22-48% of total spend. Short sessions (one task, commit, compact or restart) stop stale tool output being replayed.
- Comet's own team cut median output cost from $229 to $181 per million output tokens (21%) by centralising rules, moving always-on skills to on-demand and keeping sessions short.

## Links

- [Opik on GitHub](https://github.com/comet-ml/opik) — Open-source LLM tracing and evaluation platform behind the cost dashboard. (not read: fetch limit)

## Packages and tools

- [Opik](https://github.com/comet-ml/opik) — Open-source LLM observability, tracing and evals from Comet; Cost Intelligence adds Claude Code token attribution. · area: observability
- [opik-claude-code-plugin](https://github.com/comet-ml/opik-claude-code-plugin) — Free Claude Code plugin for session-level tracing with span breakdowns. · area: ai-llm
- [Claude Code](https://www.anthropic.com/claude-code) — Anthropic's coding agent; /cost and /context show totals and a context snapshot but not attribution over time. · area: ai-llm
- [Checkmarx AI Inventory](https://checkmarx.com/) — Sponsor tool that scans a codebase for LLM APIs, MCP servers, agents, plugins and datasets and exports an AI-BOM. · area: security

## Worth learning next

- Audit your own Claude Code setup: count MCP tools, measure CLAUDE.md tokens, and compare a session's cost with thinking at medium vs high.
- How Anthropic prompt caching prices cache writes and reads, and which context changes break the cache prefix.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/why-86-of-claude-code-bill-has-nothing
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19fb535dbd5913c8)
