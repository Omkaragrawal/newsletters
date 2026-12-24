---
title: "AI Resources of the Week #14: AI developer tools, agents, and AI systems"
source: "Dan's AI Notes"
date: 2026-08-31
topic: ai-engineering
tags: [coding-agents, agent-harness, mcp, agent-orchestration, digest]
link: "https://dankornas.substack.com/p/ai-resources-of-the-week-14-ai-developer"
gmail_thread: "1a05783e28af5088"
---

## Summary

A weekly shortlist of five GitHub repos for AI builders plus a book pick. The picks are a Claude Code and TradingView MCP setup that checks a rules file and limits before placing exchange orders, a minimal Python coding agent meant to be read end to end, a curated list of AI tools for economics research, a pattern library and CLI for running agents in repeatable loops around a codebase, and a desktop harness for supervising several terminal coding agents. The book pick is the second edition of Grokking Machine Learning for rebuilding ML fundamentals.

## Key takeaways

- To understand coding agents, read a small one: a compact core still shows the essential parts (the loop, model interface, context handling, tools and sessions) without hundreds of thousands of lines.
- Repeatable agent work needs a loop, not a better prompt: discover work, hand it to an agent, verify the result, and persist state between runs.
- Supervising many terminal agents works better with per-session memory, a mailbox for messages, and an orchestrator that routes work and escalates critical decisions to a human.
- When an agent can act on money (placing trades), put the risk checks in configuration and code that run before the order, not in the prompt.
- If your ML knowledge has become "API-shaped", revisit preprocessing, model choice and evaluation before reaching for a bigger model.

## Links

- [claude-tradingview-mcp-trading](https://github.com/jackson-video-resources/claude-tradingview-mcp-trading) — JavaScript repo connecting Claude Code and TradingView via MCP to trade on an exchange, checking market data and configured limits from a rules.json strategy first. (not read: fetch limit)
- [CoreCoder](https://github.com/he-yufeng/CoreCoder) — Minimal Python coding agent that exposes the loop, model interface, context handling, tools and sessions in a small codebase. (not read: fetch limit)
- [awesome-ai-for-economists](https://github.com/hanlulong/awesome-ai-for-economists) — Curated list of AI tools, libraries and resources for economics research, teaching and policy work. (not read: fetch limit)
- [loop-engineering](https://github.com/cobusgreyling/loop-engineering) — Pattern library and CLI with starter patterns for discovering work, delegating to agents, verifying results and persisting state. (not read: fetch limit)
- [munder-difflin](https://github.com/chaitanyagiri/munder-difflin) — Desktop harness that runs terminal coding agents with per-session memory, mailboxes, a shared office UI and an escalating orchestrator. (not read: fetch limit)
- Grokking Machine Learning, 2nd edition (Manning) — The issue's book pick for rebuilding intuition about preprocessing, model choice and evaluation. (not read: failed)

## Packages and tools

- [CoreCoder](https://github.com/he-yufeng/CoreCoder) — Small, forkable Python coding agent for learning agent internals. · area: ai-llm
- [loop-engineering](https://github.com/cobusgreyling/loop-engineering) — CLI toolkit and patterns for running agent loops around a codebase. · area: ai-llm
- [munder-difflin](https://github.com/chaitanyagiri/munder-difflin) — Multi-agent desktop harness for terminal coding agents. · area: ai-llm
- [claude-tradingview-mcp-trading](https://github.com/jackson-video-resources/claude-tradingview-mcp-trading) — Claude Code plus TradingView MCP trading workflow. · area: ai-llm

## Worth learning next

- Read a minimal coding agent's loop and context handling, then compare it with how Claude Code or Codex manage context.
- Sketch a discover-delegate-verify-persist loop for one recurring backend chore, such as dependency upgrades.

## Source

- Issue on the web: https://dankornas.substack.com/p/ai-resources-of-the-week-14-ai-developer
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a05783e28af5088)
