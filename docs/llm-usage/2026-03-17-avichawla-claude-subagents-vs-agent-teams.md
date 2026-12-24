---
title: "Claude Subagents vs. Agent Teams"
source: "Daily Dose of Data Science"
date: 2026-03-17
topic: llm-usage
tags: [subagents, multi-agent, agent-orchestration, claude, context-engineering]
link: "https://blog.dailydoseofds.com/p/claude-subagents-vs-agent-teams"
gmail_thread: "19cf81e64916d02e"
---

## Summary

Avi Chawla compares Claude's two multi-agent models. Sub-agents are short-lived specialists with their own context window that return only a compressed result to the parent; agent teams are long-running teammates that share a task list, message each other directly and coordinate on dependencies. The post then covers how to split work by context rather than by role, five orchestration patterns, when not to use multiple agents, and the three common failure modes.

## Key takeaways

- Split work by context, not by role: planner/implementer/tester agents lose information at every handoff. If two subtasks need overlapping context (for example implementing a feature and writing its tests), keep them in one agent.
- Sub-agents are fire-and-forget: isolated context, one job, only the final result flows back, and they can't spawn other sub-agents or talk to each other. Their main value is compression, keeping exploration noise out of the parent's context. The `description` field is the routing signal, so make it specific.
- Agent teams persist, share a task list with dependencies (for example a test-writer task `blockedBy` the backend task) and message peers directly; use them when a discovery in one thread changes what another should do.
- Five patterns cover most needs: prompt chaining, routing (cheap model for easy queries), parallelisation (voting or sectioning), orchestrator-worker (the dominant production design) and evaluator-optimizer loops.
- Multi-agent earns its cost only for context protection, true parallel search, or specialisation (conflicting system prompts, too many tools). Don't let parallel agents write code at the same time: their implicit assumptions conflict at merge; use sub-agents to explore and answer questions.
- Failure modes: vague task briefs cause duplicate work, verifier agents declare success without running checks (give explicit pass criteria), and token costs compound (tier models and add budget limits).
- Start with one agent, push it until it breaks, and add complexity only where a measured problem shows up.

## Links

- [AI Agent Crash Course — Part 1](https://blog.dailydoseofds.com/p/ai-agent-crash-coursepart-1) — Start of the author's multi-part agents course (fundamentals, then tools, flows, memory, ReAct, planning and multi-agent patterns from scratch). (not read: fetch limit)

## Packages and tools

- [Claude Agent SDK](https://github.com/anthropics/claude-agent-sdk-python) — SDK used in the post's example to define sub-agents with their own prompts, tools and descriptions · area: ai-llm

## Worth learning next

- Context-centric task decomposition for coding agents in a Node.js codebase: what to delegate to read-only sub-agents.
- Orchestrator-worker with model routing and per-run token budgets.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/claude-subagents-vs-agent-teams
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19cf81e64916d02e)
