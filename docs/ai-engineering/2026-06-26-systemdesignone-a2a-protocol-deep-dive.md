---
title: "A2A Protocol - Deep Dive"
source: "System Design One"
date: 2026-06-26
topic: ai-engineering
tags: [a2a, agent-protocols, multi-agent, mcp, agent-orchestration, json-rpc]
link: "https://newsletter.systemdesign.one/p/agent-to-agent-protocol"
gmail_thread: "19f042c9e87498e7"
---

## Summary

A guest post by backend and AI engineer Eric Roby explains Google's Agent2Agent (A2A) protocol, the open standard for agents from different vendors and frameworks to discover each other, hand off tasks and return results. MCP connects an agent to tools; A2A is the coordination layer between agents, so a LangGraph agent can delegate to a CrewAI or ADK agent without custom glue. The free part covers the five v1.0 design principles, Agent Cards for discovery, the task lifecycle, messages, parts and artifacts, orchestration topologies, interaction patterns and the three wire bindings. The second half (A2A vs MCP, the wider interoperability stack, production pitfalls and a build guide) is for paid members only, so this note covers the free part.

## Key takeaways

- A2A is built on boring standards on purpose: HTTP, JSON-RPC 2.0 and Server-Sent Events, with gRPC and plain HTTP REST bindings added in v1.0; all three share one data model defined in `a2a.proto`, so the binding is a deployment choice and existing gateways, load balancers and tracing keep working.
- Discovery works through an Agent Card, a JSON document at `/.well-known/agent-card.json` (RFC 8615) listing the agent's name, endpoint, input/output MIME types, skills with examples, auth schemes (OpenAPI-style) and supported features; an Extended Agent Card behind authentication hides sensitive skills from public discovery.
- Work is a stateful Task, not a function call: nine states (submitted, working, input-required, auth-required, completed, failed, canceled, rejected, unknown), so a remote agent can pause to ask for more input or for authorisation before doing something destructive.
- Messages carry Parts (text, file by URI or bytes, structured JSON data); outputs are Artifacts made of Parts that can be streamed; a `contextId` groups related tasks like a conversation thread.
- Agents stay opaque: they expose skills and results, never their internal plans, prompts or tools, which is what lets companies interoperate without sharing internals.
- Pick the interaction style by task length: synchronous request-response for quick jobs, SSE streaming to show progress, and push notifications to a client webhook for long-running work where holding a connection open is wasteful.
- A2A is a protocol, not a topology: most real systems start with a central orchestrator agent delegating to specialists (easier to trace and debug) and only move to a peer-to-peer swarm once observability and trust controls are in place.

## Links

- Two orchestration patterns (linked explainer on centralised orchestrators vs decentralised swarms) — The issue links a deeper piece on the two multi-agent topologies; the email only has a tracking redirect. (not read: link not resolved)

## Packages and tools

- [A2A protocol](https://github.com/a2aproject/A2A) — Open Agent2Agent specification and SDKs for agent discovery, task delegation and streaming between agents. · area: ai-llm
- [Model Context Protocol](https://modelcontextprotocol.io/) — Standard for connecting an agent to tools and data sources; complementary to A2A. · area: ai-llm
- [LangGraph](https://github.com/langchain-ai/langgraph) — Graph-based agent orchestration framework, named as one of the silos A2A bridges. · area: ai-llm
- [CrewAI](https://github.com/crewAIInc/crewAI) — Multi-agent framework, another example of framework lock-in. · area: ai-llm
- [Agent Development Kit (ADK)](https://github.com/google/adk-python) — Google's agent framework with A2A support. · area: ai-llm
- [AutoGen](https://github.com/microsoft/autogen) — Microsoft's multi-agent framework, also cited as a silo. · area: ai-llm

## Worth learning next

- Expose a small Node.js service as an A2A remote agent: publish an Agent Card, implement `message/send` and `tasks/get`, and stream progress over SSE.
- Compare A2A task states and push notifications with webhook and job-queue designs you already use (idempotent callbacks, retries, status polling).

## Source

- Issue on the web: https://newsletter.systemdesign.one/p/agent-to-agent-protocol
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19f042c9e87498e7)
