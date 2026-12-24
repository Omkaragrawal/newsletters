---
title: "MCP vs A2A vs ACP: How AI Agents Actually Talk to Each Other"
source: "ByteByteGo"
date: 2026-07-18
topic: ai-engineering
tags: [mcp, a2a, evals, open-models, distributed-tracing, redis]
link: "https://blog.bytebytego.com/p/mcp-vs-a2a-vs-acp-how-ai-agents-actually"
gmail_thread: "19f7621fd35747b2"
---

## Summary

ByteByteGo's weekly refresher with five short explainers: the three agent communication protocols (MCP, A2A and ACP, which has merged into A2A), how evaluation differs for LLMs, RAG, coding agents and multi-agent systems, eight open models worth watching, how distributed tracing flows through an OpenTelemetry Collector, and how Redis persists data with AOF and RDB.

## Key takeaways

- MCP is agent-to-tool: the host's MCP client routes a request to an MCP server that runs the tool and returns structured output. A2A is agent-to-agent: find a peer by its Agent Card at a well-known URL, delegate, and handle an input-required pause. In production they are complementary.
- ACP took a REST-first route (Agent Manifest, direct HTTP, sync or async SSE) and has been merged into A2A.
- Every eval is task + eval data + grader. RAG needs two grades (retrieval: right docs; generation: faithful answer); coding agents are graded mostly by running unit tests on the final patch; multi-agent systems mix code tests, LLM-as-judge and human review for coordination and role adherence.
- Redis AOF executes a command in memory then appends it to a log (replayable, durable); RDB forks a bgsave child that snapshots memory using copy-on-write. Production often uses both: RDB for fast reloads, AOF for everything since the last snapshot.
- Tracing pipeline: services emit traces, logs and metrics; the OpenTelemetry Collector receives them in one format and splits them into streams that are processed, stored and visualised.
- Open models to watch: Inkling (strongest US open model), Nemotron 3 Ultra (Mamba hybrid, cheap long context), GLM-5.2 (coding), Kimi K2.6 (long agent tasks), DeepSeek-V4 Pro (cheap API), Qwen3.6-35B (fits one 24 GB GPU), Gemma 4 31B (on-device multimodal), MiniMax M3 (native video input).

## Packages and tools

- [Model Context Protocol](https://modelcontextprotocol.io/) — Standard for agents calling tools through MCP servers. · area: ai-llm
- [A2A protocol](https://a2a-protocol.org/) — Agent-to-agent protocol with Agent Cards; ACP has been merged into it. · area: ai-llm
- [OpenTelemetry Collector](https://github.com/open-telemetry/opentelemetry-collector) — Receives, processes and exports traces, logs and metrics. · area: observability
- [Redis](https://github.com/redis/redis) — In-memory database with AOF and RDB persistence. · area: databases-orms

## Worth learning next

- Expose one internal Node.js service as an MCP server and see where A2A would be needed instead.
- Configure Redis with both RDB and AOF (`appendfsync everysec`) and measure recovery time after a crash.

## Source

- Issue on the web: https://blog.bytebytego.com/p/mcp-vs-a2a-vs-acp-how-ai-agents-actually
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19f7621fd35747b2)
