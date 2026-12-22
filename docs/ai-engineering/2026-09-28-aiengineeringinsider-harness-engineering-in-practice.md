---
title: "Harness Engineering in Practice: Building Agent, Agentic & Evaluation Harnesses"
source: "AI Engineering Insider"
date: 2026-09-28
topic: ai-engineering
tags: [agents, agent-harness, local-llm, mcp, tool-calling]
link: "https://aiengineeringinsider.substack.com/p/harness-engineering-in-practice-building"
gmail_thread: "1a0e73ca9119566b"
---

## Summary

Walks through turning a small local model into a coding agent by wrapping it in an agent harness. Qwen2.5:3B runs under Ollama (OpenAI-compatible endpoint), and DeepSeek Harness, a plugin-based runtime built on Cordis, supplies the agent loop, tool runtime, MCP client, plugins and session state. The model only emits tool calls; the harness executes them (file reads, shell, pytest) and feeds results back until a final answer. Promotes the author's e-book; part of the post is for paid subscribers (free preview only).

## Key takeaways

- The model decides, the harness executes: tools, filesystem and shell access belong to the runtime, which is also where security boundaries live.
- The core loop is generate → if tool call, execute and append result → repeat; production harnesses add streaming, sessions, logging and plugins around it.
- MCP standardises how tools are exposed; it does not replace the harness that runs the agent.
- A provider-adapter layer keeps the agent unaware of whether the model is local (Ollama) or hosted.
- Store the full trajectory (decisions, tool calls, results) so a failure can be traced to the exact step instead of blaming "the LLM".

## Links

- [Harness Engineering in Practice](https://aiengineeringinsider.substack.com/p/harness-engineering-in-practice-building) — the post itself; e-book links were tracking redirects that could not be resolved.

## Packages and tools

- [Ollama](https://ollama.com/) — Local model server with an OpenAI-compatible API, used to run Qwen2.5:3B. · area: ai-llm
- [Qwen2.5](https://github.com/QwenLM/Qwen2.5) — Open-weight model family; the 3B variant is the agent's model here. · area: ai-llm

## Worth learning next

- Sandboxing tool execution for agents (containers, allow-lists).
- Building a minimal tool-calling loop yourself before adopting a framework.

## Source

- Issue on the web: https://aiengineeringinsider.substack.com/p/harness-engineering-in-practice-building
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0e73ca9119566b)
