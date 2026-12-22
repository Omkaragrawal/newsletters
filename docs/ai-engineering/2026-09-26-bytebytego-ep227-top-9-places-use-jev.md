---
title: "EP227: Top 9 Places to Use Jev"
source: "ByteByteGo"
date: 2026-09-26
topic: ai-engineering
tags: [model-routing, mcp, claude-code, context-engineering, guardrails]
link: "https://blog.bytebytego.com/p/ep227-top-9-places-to-use-jev"
gmail_thread: "1a0de24cea753ebc"
---

## Summary

ByteByteGo's weekly refresher. Main items: nine places to use a fast, cheap decision model (TypeSafe's Jev) instead of an LLM; the difference between an LLM, RAG, an AI agent and agentic AI; MCP vs function calling; and the nine layers Claude Code assembles into its context window before each model call. The rest promotes a webinar and the "Rebuild YouTube with AI" course.

## Key takeaways

- Use the LLM for generation and a cheap classifier/decision model for the decisions around it: model routing, prompt guardrails, gating tool calls by permission category, inbox triage, reranking, eval scoring, bulk labelling, real-time loop decisions and confidence gating.
- LLM generates from parameters; RAG adds a retriever but still does not guarantee correctness; an agent loops plan → tool call → observe toward a goal; agentic AI coordinates several agents through an orchestration layer and shared task state.
- MCP and function calling share the same loop (model emits a tool call, runtime executes, result goes back); the difference is where the function runs: locally in the runtime vs on a remote MCP server reached over the protocol.
- Claude Code's context, in order: system prompt, environment info (git status, branch, date), CLAUDE.md hierarchy (managed → user → project → local), auto memory (up to 5 relevant memory files prefetched), path-scoped rules loaded lazily, tool metadata (skills, MCP tools, deferred definitions), conversation history, tool results, and compact summaries replacing old history.

## Links

- [EP227: Top 9 Places to Use Jev](https://blog.bytebytego.com/p/ep227-top-9-places-to-use-jev) — The issue itself; the YouTube talk "Ex-YouTube Engineer Rebuilds YouTube in 45 Mins" had no resolvable link, and the other links are sponsor and course promos.

## Worth learning next

- Exposing a Node.js service's operations as an MCP server vs as local function-calling tools.
- Structuring CLAUDE.md and path-scoped rules for a backend monorepo.

## Source

- Issue on the web: https://blog.bytebytego.com/p/ep227-top-9-places-to-use-jev
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0de24cea753ebc)
