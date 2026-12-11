---
title: "EP232: 6 Frequently Used Orchestration Frameworks in an AI system"
source: "ByteByteGo"
date: 2026-11-07
topic: ai-engineering
tags: [ai-agents, multi-agent, cost-optimization, sql, prompt-caching]
link: "https://blog.bytebytego.com/p/ep232-6-frequently-used-orchestration"
---

## Summary
This weekly refresher compares six agent orchestration frameworks by how they control flow, from graph-based (LangGraph, Microsoft Agent Framework) to role-based (CrewAI), LLM-driven handoffs (OpenAI Agents SDK), hybrid root-agent delegation (Google ADK) and the single agent loop of the Claude Agent SDK. It then lists six ways to cut AI costs, walks through the stages of executing a SQL query inside a database, and traces how one request flows through a coding agent's loop from prompt to tool call to result.

## Key takeaways
- Orchestration styles differ mainly in who decides the next step: an explicit graph, assigned roles, the model itself, or a developer-defined strategy with a root agent.
- Cost levers: prompt caching of stable prefixes, routing easy queries to small models, batch APIs for async jobs, semantic caching via embeddings, trimming context and distilled or quantized models.
- SQL execution goes parse/validate, rewrite, optimize and choose a plan, execute the plan tree, read from cache or storage, then return rows.
- A coding agent is a loop: wrap the prompt with repo context, propose an action, check permissions, dispatch the tool, return the result, and repeat until no tool calls remain.
- The permission check between "proposed action" and "tool call" is where safety for coding agents lives.

## Worth learning next
- Build a tiny agent loop in Node.js with a permission gate before each tool call to see these steps in practice.
- Run EXPLAIN ANALYZE on a slow query in your own database to see the optimizer's chosen plan.
