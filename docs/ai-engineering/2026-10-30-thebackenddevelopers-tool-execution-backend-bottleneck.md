---
title: "Tool Execution: The New Backend Bottleneck for AI Agents"
source: "The Backend Developers"
date: 2026-10-30
topic: ai-engineering
tags: [mcp, tool-calling, latency, caching, durable-execution, ai-agents]
link: "https://thebackenddevelopers.substack.com/p/tool-execution-the-new-backend-bottleneck"
gmail_thread: "1a18b21ec5d0c041"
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

## Links

- [The next generation of MCP](https://blog.cloudflare.com/mcp-v2) — Cloudflare announces the 2026-07-28 MCP specification, which makes the protocol stateless by removing the required handshake and session headers so servers can run on Workers without session state. It also covers multi-round-trip elicitation, routing headers for gateways, stricter authorization, a deprecation lifecycle and SDK migration.
- [6 Critical Challenges Facing the MCP in 2026](https://medium.com/@MattLeads/6-critical-challenges-facing-the-mcp-in-2026-06258e914402) — Matt Mochalkin argues MCP is structurally fragile, walking through risks such as typosquatted registry clones, unsafe STDIO launch commands, prompt injection, weak authentication and tool-schema "context rot", and recommends sandboxing, egress filtering and human approval.
- [Is MCP dead in 2026? Why enterprises still need MCP](https://tyk.io/learning-center/is-mcp-dead-in-2026-why-enterprises-still-need-mcp/) — Tyk argues the "MCP is dead" backlash comes mostly from small teams worried about token overhead, while enterprises still need MCP for authentication, audit and governance, with an API gateway as the control plane for agent-to-tool traffic.
- [Best Guide to the Model Context Protocol (MCP) in 2026](https://www.200oksolutions.com/blog/best-guide-to-the-model-context-protocol-mcp-in-2026/) — A beginner's explainer of MCP's host, client and server pieces, how it complements rather than replaces APIs, its move to Linux Foundation governance and a stateless spec update, plus advice on scoping tool access.
- [MCP went stateless: Is your AWS MCP server deployment well-architected?](https://aws.amazon.com/blogs/architecture/mcp-went-stateless-is-your-aws-mcp-server-deployment-well-architected/) — AWS explains that the July 2026 stateless MCP spec drops the initialisation handshake and session ID header, so AWS-hosted servers can usually drop sticky routing and session stores. It maps the change to the Well-Architected Agentic AI Lens and advises keeping session infrastructure until old-protocol clients are retired.
- [Model Context Protocol: Security Risks and Mitigations](https://socprime.com/blog/mcp-security-risks-and-mitigations/) — Explains how MCP hosts, clients and servers connect assistants to tools, and the risks this opens: prompt injection, tool poisoning, token passthrough, session hijacking and excessive permissions. It recommends least-privilege scopes, tool allowlists, token validation, sandboxing and central audit logs.
- [The State of the Model Context Protocol (MCP) Ecosystem](https://micheallanham.substack.com/p/the-state-of-the-model-context-protocol) — A newsletter survey of MCP ecosystem growth. (summary from the article)
- [Code execution with MCP: Building more efficient agents](https://www.anthropic.com/research/code-execution-with-mcp) — Anthropic argues that loading many MCP tool definitions and passing every intermediate result through the model wastes tokens. It proposes exposing MCP servers as code APIs that agents call from a sandbox, loading only the tools needed and filtering data before it reaches the model, at the cost of needing secure sandboxing.
- [Building AI Agents That Actually Work: A Practical Guide for 2026](https://bitpixelcoders.com/blog/building-ai-agents-that-actually-work-a-practical-guide-for-2026) — A hands-on guide to production agents covering architecture, prompts, a comparison of the OpenAI Agents SDK, LangGraph and the Vercel AI SDK, memory, multi-agent design and cost tactics like model routing and caching.
- [Mapping AI Agent Patterns to Integration Platforms: The 2026 Tutorial](https://truto.one/blog/mapping-ai-agent-patterns-to-integration-platforms-2026-tutorial/) — Argues agents usually fail on integration plumbing such as OAuth tokens, pagination and rate limits, then maps five agent patterns to iPaaS, agent-native tools and unified APIs, with code for rate-limit handling.
- [Part 3: AI Agents at Scale: A Masterclass in Production](https://medium.com/@vinodkrane/part-3-ai-agents-at-scale-a-masterclass-in-production-d5b9414fdbe3) — The third part of a series on scaling agents to production, covering cutting token use, reducing latency with parallel calls, streaming and caching, single- versus multi-agent designs and orchestration for thousands of users.
- [AI agents in production: LangChain and CrewAI patterns 2026](https://daily.dev/blog/ai-agents-guide-for-developers-langchain-crewai/) — A guide to running agents in production with LangChain and CrewAI, when one agent beats many, and safeguards such as iteration limits, cost budgets, step logging, human approval for risky actions and small tool sets.
- [The Concurrency Mistake Hiding in Every FastAPI AI Service](https://jamwithai.substack.com/p/the-concurrency-mistake-hiding-in) — Explains how blocking calls inside async FastAPI routes stall the event loop, and how to use async clients for model API calls, process pools or inference servers for local compute, and queues for long jobs.
- [Cost Optimization on the Claude API](https://platform.claude.com/cookbook/cost-optimization-cost-optimization) — An eval-driven Claude Cookbook notebook that cuts a sample claims agent's cost one lever at a time, prompt caching, token limits, loop efficiency, the Batch API and model choice, measuring cost and pass rate for each.
- [AI Agent Framework Selection Guide](https://blog.dataopslabs.com/ai-agent-framework-selection-guide) — Compares LangChain, LangGraph, Google ADK and AWS Strands, matching each to prototypes, stateful production, Google Cloud or AWS serverless, with 12 production principles and a use-case decision matrix.

## Packages and tools

- [Model Context Protocol](https://modelcontextprotocol.io/) — Open protocol for connecting agents to tools; the July 2026 revision made it stateless. · area: ai-llm
- [Cloudflare AI Gateway](https://developers.cloudflare.com/ai-gateway/) — Proxy for LLM calls with caching, rate limiting and logging. · area: ai-llm
- [FastAPI](https://fastapi.tiangolo.com/) — Async Python web framework used for tool servers in the article's examples. · area: web-frameworks
- [Vercel AI SDK](https://www.npmjs.com/package/ai) — TypeScript toolkit for LLM apps and tool calling. · area: ai-llm
- [Mastra](https://www.npmjs.com/package/@mastra/core) — TypeScript agent framework named in the framework layering discussion. · area: ai-llm
- [Vercel AI Gateway](https://vercel.com/docs/ai-gateway) — Hosted gateway routing calls across model providers. · area: ai-llm
- [LangGraph](https://www.langchain.com/langgraph) — Graph-based agent orchestration library from LangChain. · area: ai-llm
- [OpenAI Agents SDK](https://github.com/openai/openai-agents-python) — OpenAI's framework for building tool-using agents. · area: ai-llm
- [CrewAI](https://www.crewai.com/) — Multi-agent orchestration framework. · area: ai-llm
- [Temporal](https://temporal.io/) — Durable execution platform, recommended to make agent workflows survive failures without retry storms. · area: messaging-queues

## Worth learning next

- Building an async MCP tool server in Node.js with request coalescing (single-flight) and a Redis TTL cache.
- Durable workflows with Temporal's TypeScript SDK for retry-safe, idempotent agent tool calls.

## Source

- Issue on the web: https://thebackenddevelopers.substack.com/p/tool-execution-the-new-backend-bottleneck
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a18b21ec5d0c041)
