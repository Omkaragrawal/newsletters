---
title: "AI Agent Engineering Interview #9 - The Role-Based Multi-Agent Trap"
source: "AI Interview Prep"
date: 2026-09-28
topic: ai-engineering
tags: [agents, multi-agent, context-management, interview-prep]
link: "https://aiinterviewprep.substack.com/p/ai-agent-engineering-interview-9"
gmail_thread: "1a0e75ac7ccba246"
---

## Summary

An interview-style question on why a PM → coder → tester agent pipeline wins on standard GitHub issues but breaks on tasks of a different shape. The answer: the role pipeline hard-codes one task shape (spec, implement, test) with no replanning, and every agent handoff is a lossy summary that drops details the next agent needed. One agent with good context management (compaction, a running plan, a scratchpad) often beats it.

## Key takeaways

- Decompose by the task's dependency graph, not by human job titles: build a per-task DAG, run independent nodes in parallel, verify each result and replan when reality differs.
- Each agent boundary is a compression step; a failure's cause may live in context only an earlier agent saw.
- Multi-agent is worth it when subtasks are truly separable, need different models or tools, or planning is harder than execution and a manager can replan.
- If none of those hold, you pay a coordination tax for nothing.

## Links

- [AI Agent Engineering Interview #9](https://aiinterviewprep.substack.com/p/ai-agent-engineering-interview-9) — the post itself.

## Worth learning next

- Context compaction and plan/scratchpad artifacts for long-running single agents.
- Orchestrator-worker patterns with dynamic replanning.

## Source

- Issue on the web: https://aiinterviewprep.substack.com/p/ai-agent-engineering-interview-9
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0e75ac7ccba246)
