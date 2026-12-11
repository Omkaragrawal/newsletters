---
title: "Tool Execution: The New Backend Bottleneck for AI Agents"
source: "The Backend Developers"
date: 2026-10-30
topic: ai-engineering
tags: [mcp, tool-calling, latency, caching, durable-execution, ai-agents]
link: "https://thebackenddevelopers.substack.com/p/tool-execution-the-new-backend-bottleneck"
---

## Summary

The issue argues that in production AI agents the slow part is no longer the model but tool execution: each agent step is a chain of serialized hops (model decides, tool server runs, result goes back), and small per-call overheads compound across dozens of steps into multi-second waits and ugly p99s. MCP's July revision to a stateless protocol moved parsing, validation and rate-limiting work onto the remote server, so MCP server deployments need re-architecting. It presents async I/O, TTL caching and request batching as the core fixes, notes how agent frameworks have settled into layers, and argues for durable execution to stop retry storms.

## Key takeaways

- Agent latency is latency compounding: sub-second tool hops multiply across iterative, serialized steps, and a slow call early in the loop cascades into timeouts.
- Stateless MCP shifts the bottleneck from client parsing to server execution, validation and rate limiting.
- Auth failures, expired tokens and rate limits trigger retries and backoffs that inflate round-trip times, so security hardening and performance tuning are now one discipline; many exposed MCP servers lack authentication.
- Mitigation trio: fully async tool servers (one sync HTTP client can stall the event loop), deterministic TTL caching of tool responses, and coalescing/batching identical concurrent calls.
- Frameworks have layered into edge/TS SDKs (Vercel AI SDK, Mastra), graph orchestrators (LangGraph, OpenAI Agents SDK, CrewAI) and AI gateways (Vercel, Cloudflare).
- Durable execution platforms such as Temporal add state persistence, idempotent retries and sandboxing so a failed tool call doesn't restart the whole agent loop.
- Public production benchmarks for tool round-trip times are scarce, so instrument your own pipeline and track your own p99s.

## Worth learning next

- Building an async MCP tool server in Node.js with request coalescing (single-flight) and a Redis TTL cache.
- Durable workflows with Temporal's TypeScript SDK for retry-safe, idempotent agent tool calls.
