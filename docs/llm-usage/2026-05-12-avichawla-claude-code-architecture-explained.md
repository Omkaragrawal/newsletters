---
title: "Claude Code's Architecture, explained visually!"
source: "Daily Dose of Data Science"
date: 2026-05-12
topic: llm-usage
tags: [claude-code, agent-harness, coding-agents, multi-agent, context-engineering]
link: "https://blog.dailydoseofds.com/p/claude-codes-architecture-explained"
gmail_thread: "19e19062dd9aa882"
---

## Summary

A visual breakdown of Claude Code as a six-layer harness around a deliberately simple agent loop. The input layer handles sessions, permission gating and trust tiers; the knowledge layer holds skills, a context compressor, a task graph and cross-session memory; the execution layer dispatches typed tools (bash, read, write, grep, glob, revert) with parallel streaming and prompt caching; the integration layer connects MCP servers and persists memory to a markdown file; the multi-agent layer offers subagents and agent teams; and an observability layer logs every tool call through an event bus with hooks. The model is one node inside a single-threaded "dumb loop": assemble context, call the model, run the requested tool, feed back, repeat.

## Key takeaways

- Keep the agent loop dumb and single-threaded; put the intelligence in the surrounding harness (permissions, context management, tools, memory, hooks).
- Context compression triggers near about 95% of the window and does structured extraction (file paths, code snippets, error history) while pruning redundant tool output, rather than a plain conversation summary.
- Prompt caching of stable prefixes cuts the cost of those tokens to roughly 10% of normal, so keep system prompts and tool definitions stable.
- Subagents are a strict parent-child pattern: own context window, focused task, results returned to the parent, no peer talk and no nested spawning.
- Agent teams run full instances coordinated by a lead through a shared JSON task list and a mailbox, each in its own git worktree so parallel edits don't conflict; changed worktrees are kept for human review.
- An event bus with lifecycle hooks gives a complete audit trail of tool calls without blocking the main loop.

## Links

- [The Anatomy of an Agent Harness](https://blog.dailydoseofds.com/p/the-anatomy-of-an-agent-harness) — The newsletter's deeper article on how Anthropic, OpenAI, LangChain and others build the harness pattern around a model loop. (not read: fetch limit)
- [Claude Subagents vs. Agent Teams](https://blog.dailydoseofds.com/p/claude-subagents-vs-agent-teams) — Earlier post detailing the two levels of parallelism and when each fits. (not read: fetch limit)
- [Graphiti](https://github.com/getzep/graphiti) — Sponsor slot pointing to an open-source library for real-time, bi-temporal knowledge graphs as agent memory, with semantic, keyword and graph search. (not read: fetch limit)

## Packages and tools

- [Claude Code](https://github.com/anthropics/claude-code) — Anthropic's terminal coding agent whose harness is mapped here. · area: ai-llm
- [Graphiti](https://github.com/getzep/graphiti) — Temporal knowledge graph library for agent memory (Python). · area: ai-llm
- [Model Context Protocol](https://modelcontextprotocol.io/) — Protocol Claude Code uses to load tools from external servers. · area: ai-llm

## Worth learning next

- Building a minimal agent harness in TypeScript: loop, typed tool registry, permission gate.
- Context compaction strategies and prompt-cache-friendly prompt layout.
- Using git worktrees to isolate parallel agents on one repo.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/claude-codes-architecture-explained
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19e19062dd9aa882)
