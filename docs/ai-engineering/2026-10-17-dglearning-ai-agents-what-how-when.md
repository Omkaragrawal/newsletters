---
title: "AI Agents: What They Are, How They Work, When to Use Them"
source: "Cracking the Tech Interview"
date: 2026-10-17
topic: ai-engineering
tags: [agents, multi-agent, tool-use, mcp, guardrails]
link: "https://dglearning.substack.com/p/ai-agents-what-they-are-how-they"
---

## Summary

An introductory guide to AI agents for software engineers. It defines an agent as an LLM given tools and memory inside a loop that keeps working until a goal is met, in contrast to a chatbot that handles a single turn. It walks through the perceive, reason, plan, act, observe and reflect loop, a taxonomy of agent types, and where agents deliver value today (coding, support, research, data work, incident response). It closes with a practical test for when to use an agent at all and the safety layer production agents need.

## Key takeaways

- Agent types: reactive (stateless), memory-augmented, tool-using (ReAct), multi-agent (orchestrator plus specialists) and autonomous long-horizon agents.
- Multi-agent setups work through separation of concerns: an orchestrator decomposes the goal, routes subtasks to narrow specialists, and owns retries, fallbacks and escalation.
- Use an agent when steps depend on earlier results, tools must be called in a dynamic order, success is checkable, and you can afford tracing and guardrails.
- Skip it when one good prompt would do, latency is tight, errors are severe without guardrails, or you lack logging; "over-agentification" is the most common mistake.
- Operational rule from incident-response agents: read access to almost everything, write access to very little, with human approval for consequential actions.
- Frameworks trade off differently: LangGraph for explicit state graphs and observability, AutoGen for agent conversations, CrewAI for role-based quick starts, and vendor SDKs for first-class model features.

## Worth learning next

- Building a small tool-using agent over MCP with explicit approval gates for writes
- Tracing agent runs with OpenTelemetry to reconstruct why an agent acted
