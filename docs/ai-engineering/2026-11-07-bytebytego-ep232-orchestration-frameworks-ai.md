---
title: "EP232: 6 Frequently Used Orchestration Frameworks in an AI system"
source: "ByteByteGo"
date: 2026-11-07
topic: ai-engineering
tags: [ai-agents, multi-agent, cost-optimization, sql, prompt-caching]
link: "https://blog.bytebytego.com/p/ep232-6-frequently-used-orchestration"
gmail_thread: "1a1b6dcd7bb07adc"
---

## Summary
This weekly refresher compares six agent orchestration frameworks by how they control flow, from graph-based (LangGraph, Microsoft Agent Framework) to role-based (CrewAI), LLM-driven handoffs (OpenAI Agents SDK), hybrid root-agent delegation (Google ADK) and the single agent loop of the Claude Agent SDK. It then lists six ways to cut AI costs, walks through the stages of executing a SQL query inside a database, and traces how one request flows through a coding agent's loop from prompt to tool call to result.

## Key takeaways
- Orchestration styles differ mainly in who decides the next step: an explicit graph, assigned roles, the model itself, or a developer-defined strategy with a root agent.
- Cost levers: prompt caching of stable prefixes, routing easy queries to small models, batch APIs for async jobs, semantic caching via embeddings, trimming context and distilled or quantized models.
- SQL execution goes parse/validate, rewrite, optimize and choose a plan, execute the plan tree, read from cache or storage, then return rows.
- A coding agent is a loop: wrap the prompt with repo context, propose an action, check permissions, dispatch the tool, return the result, and repeat until no tool calls remain.
- The permission check between "proposed action" and "tool call" is where safety for coding agents lives.

## Links

- [EP232: 6 Frequently Used Orchestration Frameworks in an AI system](https://blog.bytebytego.com/p/ep232-6-frequently-used-orchestration) — The issue itself. Apart from sponsor slots it has no outbound content links; it covers six agent orchestration frameworks, six AI cost levers, the stages of SQL query execution and the request loop inside Claude Code.

## Packages and tools

- [LangGraph](https://github.com/langchain-ai/langgraph) — Graph-based agent orchestration where nodes are steps and edges define state transitions. · area: ai-llm
- [CrewAI](https://github.com/crewAIInc/crewAI) — Role-based multi-agent framework; agents get a role and goal and work sequentially or under a manager agent. · area: ai-llm
- [Microsoft Agent Framework](https://github.com/microsoft/agent-framework) — Graph workflows for organisational processes with branching, checkpoints and human-in-the-loop pauses. · area: ai-llm
- [OpenAI Agents SDK](https://github.com/openai/openai-agents-python) — LLM-driven runtime where an agent decides whether to hand off to another agent or keep the task. · area: ai-llm
- [Google ADK](https://github.com/google/adk-python) — Agent Development Kit with hybrid control: the developer sets the strategy and a root agent splits work across sub-agents. · area: ai-llm
- [Claude Agent SDK](https://www.npmjs.com/package/@anthropic-ai/claude-agent-sdk) — SDK with no separate orchestration layer; the agent loop gathers context, calls tools and evaluates until no calls remain. · area: ai-llm
- [Claude Code](https://www.npmjs.com/package/@anthropic-ai/claude-code) — Coding agent whose request path (interface, agent loop, permission check, tool call, execution, state) the issue traces. · area: ai-llm

## Worth learning next
- Build a tiny agent loop in Node.js with a permission gate before each tool call to see these steps in practice.
- Run EXPLAIN ANALYZE on a slow query in your own database to see the optimizer's chosen plan.

## Source

- Issue on the web: https://blog.bytebytego.com/p/ep232-6-frequently-used-orchestration
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a1b6dcd7bb07adc)
