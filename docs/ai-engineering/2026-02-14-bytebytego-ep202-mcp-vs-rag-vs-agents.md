---
title: "EP202: MCP vs RAG vs AI Agents"
source: "ByteByteGo"
date: 2026-02-14
topic: ai-engineering
tags: [mcp, rag, ai-agents, agent-skills, deployment-strategies, llm-routing]
link: "https://blog.bytebytego.com/p/ep202-mcp-vs-rag-vs-ai-agents"
gmail_thread: "19c5d01093393eee"
---

## Summary

A weekly ByteByteGo refresher with five short explainers. It separates MCP, RAG and agents as answers to different questions (how a model reaches tools, what it knows at runtime, and how it acts in a loop), walks through how ChatGPT's GPT-5 system routes prompts between a fast model and a reasoning model per mode, and explains Agent Skills as on-demand playbooks. It closes with a list of 12 architecture concepts and a comparison of deployment strategies (multi-service, blue-green, canary, A/B).

## Key takeaways

- MCP, RAG and agents are layers, not rivals: MCP standardises how tools are exposed and called, RAG injects retrieved documents into the prompt of a frozen model and never acts, and an agent runs the observe-reason-act loop that may use both.
- GPT-5 is a routed system: Instant goes to a fast non-reasoning model, Thinking to a reasoning model, Auto adds a lightweight classifier that picks between them, and Pro samples several reasoning attempts and keeps the best by a reward model; safety classifiers run in parallel throughout.
- Agent Skills keep context small: the runtime sends only a short index of skill names and descriptions, the model asks for one, and only then is that skill's SKILL.md loaded into context.
- Blue-green gives the simplest rollback but doubles environment cost; canary is cheaper and also easy to roll back but means testing on production with close monitoring; deploying many services at once makes dependencies and rollback hard.
- The 12-concept list (load balancing, caching, CDN, queues, pub/sub, API gateway, circuit breaker, service discovery, sharding, rate limiting, consistent hashing, auto scaling) is a compact checklist for design reviews.

## Packages and tools

- [Model Context Protocol](https://github.com/modelcontextprotocol/modelcontextprotocol) — Open standard for exposing tools and data to LLMs with discovery, invocation and structured results. · area: ai-llm

## Worth learning next

- Building an MCP server in Node.js that exposes an internal API, and when RAG over the same data is the better fit.
- Canary releases on Kubernetes (Argo Rollouts or a service mesh) with automatic rollback on error-rate metrics.

## Source

- Issue on the web: https://blog.bytebytego.com/p/ep202-mcp-vs-rag-vs-ai-agents
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19c5d01093393eee)
