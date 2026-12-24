---
title: "EP209: 12 Claude Code Features Every Engineer Should Know"
source: "ByteByteGo"
date: 2026-04-04
topic: llm-usage
tags: [claude-code, hooks, subagents, agentic-rag, load-balancing]
link: "https://blog.bytebytego.com/p/ep209-12-claude-code-features-every"
gmail_thread: "19d5921561dfd74e"
---

## Summary

This weekly ByteByteGo refresher lists twelve Claude Code features worth knowing, from CLAUDE.md project memory to hooks, MCP, plugins and subagents. It also explains how agentic RAG differs from a fixed retrieve-then-generate pipeline, gives a diagram-based overview of REST API principles, and lists seven common load balancer use cases. The issue ends by announcing a behavioral-interview book.

## Key takeaways

- Claude Code's main levers: CLAUDE.md (rules read at the start of every session), permissions (which tools it may use), plan mode (review the plan before code changes), checkpoints (snapshots to revert to), skills (reusable instruction files), hooks (shell scripts on events such as PreToolUse and PostToolUse), MCP (external tools and data), plugins (bundles of skills, MCP servers and hooks), /context, custom slash commands, compaction and subagents for parallel work.
- Hooks are the deterministic part: use them for checks that must always run (formatting, tests, blocking risky commands) rather than relying on the model to remember.
- Agentic RAG puts an agent in front of retrieval: it uses short- and long-term memory, picks a retrieval strategy and tools (vector search, other agents, MCP servers), and can refine the query before passing the combined context to the LLM.
- Load balancers do more than spread traffic: SSL termination, session persistence, failover away from unhealthy nodes, horizontal scaling, DDoS mitigation through rate limiting, and health monitoring.

## Packages and tools

- [Claude Code](https://github.com/anthropics/claude-code) — Anthropic's terminal coding agent with CLAUDE.md memory, plan mode, checkpoints, skills, hooks, MCP, plugins and subagents · area: ai-llm

## Worth learning next

- Writing PreToolUse/PostToolUse hooks and a project CLAUDE.md for a Node.js backend repo.
- Agentic RAG versus plain RAG: when query rewriting and tool choice are worth the extra latency.

## Source

- Issue on the web: https://blog.bytebytego.com/p/ep209-12-claude-code-features-every
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19d5921561dfd74e)
