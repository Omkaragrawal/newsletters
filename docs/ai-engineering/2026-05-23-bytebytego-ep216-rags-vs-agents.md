---
title: "EP216: RAGs vs Agents"
source: "ByteByteGo"
date: 2026-05-23
topic: ai-engineering
tags: [rag, agents, claude-code, context-compaction, reverse-proxy, api-gateway]
link: "https://blog.bytebytego.com/p/ep216-rags-vs-agents"
gmail_thread: "19e5579c82abdd84"
---

## Summary

ByteByteGo's weekly refresher #216 has four explainers. It contrasts RAG (embed the query, retrieve chunks, stuff them into the prompt, generate once) with agents (an LLM in a reasoning loop that picks and runs tools until done). It separates forward proxies, reverse proxies and API gateways by which side they represent. Two Claude Code pieces, based on its source, trace one request through the agent loop and permission system, and list the five context-management strategies it runs before each model call.

## Key takeaways

- Use RAG when the answer lives in your documents (one retrieval, one generation: cheap, predictable, easy to debug); use an agent when the answer needs actions on other systems (flexible, but more tokens and errors drift across steps).
- A forward proxy represents the client (outbound policy, caching, hiding IPs); a reverse proxy represents the server (routing, TLS termination, hiding backends, e.g. NGINX or HAProxy); an API gateway is a reverse proxy that also owns auth, rate limits, API keys, versioning and request shaping so every microservice doesn't reimplement them.
- Most real systems run all three at different layers.
- Claude Code's loop: interface wraps the prompt with repo context, the agent proposes an action, the permission system checks it, the tool runs in the shell or sandbox, the result goes back to the loop, and the turn is persisted and streamed; repeat until the model stops calling tools.
- Context is managed by lazy degradation, cheapest first: cap oversized tool results (swap for a reference), snip the oldest history, microcompact tool turns by tool_use_id to keep the prompt cache warm, collapse context at read time, and only then auto-compact with a model-written summary.

## Packages and tools

- [Claude Code](https://github.com/anthropics/claude-code) — Anthropic's coding agent, whose request flow and context compaction strategies the issue walks through. · area: ai-llm
- [NGINX](https://nginx.org/) — Web server commonly used as a reverse proxy. · area: http-networking
- [HAProxy](https://www.haproxy.org/) — Load balancer and reverse proxy. · area: http-networking

## Worth learning next

- Putting an API gateway in front of Node.js microservices (auth, rate limiting, request logging in one place)
- Hybrid designs: agents that call RAG as one of their tools
- Context budgeting for your own agents: truncating tool output and staged compaction

## Source

- Issue on the web: https://blog.bytebytego.com/p/ep216-rags-vs-agents
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19e5579c82abdd84)
