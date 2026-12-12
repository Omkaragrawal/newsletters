---
title: "AI Agents: What They Are, How They Work, When to Use Them"
source: "Cracking the Tech Interview"
date: 2026-10-17
topic: ai-engineering
tags: [agents, multi-agent, tool-use, mcp, guardrails]
link: "https://dglearning.substack.com/p/ai-agents-what-they-are-how-they"
gmail_thread: "1a149871491b56c9"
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

## Links

- [AI Agents: What They Are, How They Work, When to Use Them](https://dglearning.substack.com/p/ai-agents-what-they-are-how-they) — The article itself, which has no outbound content links: it defines agents as models with tools and memory in a goal loop, sorts them into types, lists where they work today, and gives a test for when an agent is worth the cost.

## Packages and tools

- [LangGraph](https://github.com/langchain-ai/langgraph) — Models agent behaviour as a graph of nodes and edges, recommended when you need explicit state and observability · area: ai-llm
- [AutoGen](https://github.com/microsoft/autogen) — Microsoft Research framework built around conversations between role-based agents · area: ai-llm
- [CrewAI](https://github.com/crewAIInc/crewAI) — Role-based framework for quickly standing up a team of agents · area: ai-llm
- [Claude Agent SDK](https://docs.claude.com/en/api/agent-sdk/overview) — Anthropic's agent SDK with native tool use, memory handling and MCP support · area: ai-llm
- [OpenAI Agents SDK](https://github.com/openai/openai-agents-python) — OpenAI's production agent SDK, described as the successor to Swarm · area: ai-llm
- [Swarm](https://github.com/openai/swarm) — Earlier experimental OpenAI multi-agent library, mentioned only as the predecessor · area: ai-llm
- [Model Context Protocol](https://modelcontextprotocol.io/) — Open protocol described as the standard way to connect models to tools and systems · area: ai-llm
- [GitHub Copilot Workspace](https://githubnext.com/projects/copilot-workspace) — Cited as a coding agent that takes GitHub issues through to changes · area: ai-llm
- [SWE-bench](https://www.swebench.com/) — Benchmark of real GitHub issues used to train and compare coding agents · area: testing
- [dbt](https://www.getdbt.com/) — Data transformation tool that data agents use to build models from plain-language descriptions · area: databases-orms
- [Project Mariner](https://deepmind.google/models/project-mariner/) — Google's web-browsing agent, cited as an example product · area: ai-llm
- [Operator](https://openai.com/index/introducing-operator/) — OpenAI's browser-using agent, cited as an example product · area: ai-llm

## Worth learning next

- Building a small tool-using agent over MCP with explicit approval gates for writes
- Tracing agent runs with OpenTelemetry to reconstruct why an agent acted

## Source

- Issue on the web: https://dglearning.substack.com/p/ai-agents-what-they-are-how-they
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a149871491b56c9)
