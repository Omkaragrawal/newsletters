---
title: "MCP vs Traditional API Architecture"
source: "Daily Dose of Data Science"
date: 2026-01-04
topic: ai-engineering
tags: [mcp, api-gateway, tool-calling, agents, api-design]
link: "https://blog.dailydoseofds.com/p/mcp-vs-traditional-api-architecture"
gmail_thread: "19b85f9d10fa7401"
---

## Summary

A short visual explainer contrasting the classic app architecture (client to API gateway to services) with the Model Context Protocol. Traditional APIs suit apps, but giving an AI agent access to many tools means writing a bespoke integration per tool; MCP replaces that with one protocol between AI clients (Claude, IDEs, agents) and MCP servers that wrap databases, file systems or web APIs. The issue also announces a free web version of the authors' MCP guidebook and links their nine-part MCP crash course.

## Key takeaways

- MCP turns an N-agents by M-tools integration problem into N+M: each tool provider ships one MCP server, and any MCP-capable client can use it.
- An API gateway routes app traffic to services; an MCP layer instead sits between agents and backend resources and describes tools, resources and prompts so the model can discover and call them.
- The agent doesn't need to know what sits behind a server (database, files, HTTP API) — the protocol hides it, which also means the server is where you enforce permissions and sandboxing.
- Per the linked course, MCP servers expose four primitives (tools, resources, prompts, sampling) over JSON-RPC, and should be tested with MCP Inspector and sandboxed (e.g. read-only Docker containers with no network) against prompt injection and tool poisoning.

## Links

- [What is MCP? (MCP Guidebook)](https://www.dailydoseofds.com/what-is-mcp/) — Free first chapter of the web guidebook, introducing MCP as a standard "universal connector" between models and external tools, with further chapters on architecture and primitives.

### MCP crash course

- [Part 1: fundamentals](https://www.dailydoseofds.com/model-context-protocol-crash-course-part-1/) — Why MCP exists: context-window limits, early workarounds like summarisation and retrieval, and ad-hoc tool calling before standards. (not read: paywall)
- [Part 2: capabilities and JSON-RPC](https://www.dailydoseofds.com/model-context-protocol-crash-course-part-2/) — The four server primitives (tools, resources, prompts, sampling) and the communication protocol, with hands-on examples. (not read: paywall)
- [Part 3: custom MCP client](https://www.dailydoseofds.com/model-context-protocol-crash-course-part-3/) — Builds a Python MCP client from scratch, walks the MCP lifecycle and compares MCP with plain API calls and function calling. (not read: paywall)
- [Part 4: tools, resources and prompts](https://www.dailydoseofds.com/model-context-protocol-crash-course-part-4/) — Resources and prompts versus tools, server-side implementation, use in Claude Desktop, and a job-search server combining all three. (not read: paywall)
- [Part 5: sampling](https://www.dailydoseofds.com/model-context-protocol-crash-course-part-5/) — How a server asks the client's LLM for a completion mid-task, with FastMCP code, model preferences and error handling. (not read: paywall)
- [Part 6: testing and security](https://www.dailydoseofds.com/model-context-protocol-crash-course-part-6) — Testing servers with MCP Inspector and the main risks (prompt injection, tool poisoning, server impersonation, over-exposed capabilities) plus MCP Roots for boundaries. (not read: paywall)
- [Part 7: sandboxing](https://www.dailydoseofds.com/model-context-protocol-crash-course-part-7) — Containerising a FastMCP server with a hardened Dockerfile: read-only filesystem, no network, memory limits, dropped Linux capabilities. (not read: paywall)
- [Part 8: agent frameworks](https://www.dailydoseofds.com/model-context-protocol-crash-course-part-8) — Connecting MCP to LangGraph, LlamaIndex, CrewAI and PydanticAI, plus streamable HTTP transport and elicitation. (not read: paywall)
- [Part 9: deep research assistant](https://www.dailydoseofds.com/model-context-protocol-crash-course-part-9/) — Builds a LangGraph research assistant using a custom vector-search MCP server and a web-scraping server. (not read: paywall)

## Packages and tools

- [Model Context Protocol](https://modelcontextprotocol.io/) — Open protocol connecting AI clients to tools and data through MCP servers · area: ai-llm
- [FastMCP](https://gofastmcp.com) — Python framework used in the course to build MCP servers · area: ai-llm
- [MCP Inspector](https://github.com/modelcontextprotocol/inspector) — Web tool for testing MCP servers without LLM calls · area: testing
- [LangGraph](https://github.com/langchain-ai/langgraph) — Agent framework integrated with MCP in the course · area: ai-llm
- [LlamaIndex](https://www.llamaindex.ai/) — Data and agent framework with MCP integration · area: ai-llm
- [CrewAI](https://www.crewai.com/) — Multi-agent framework with MCP integration · area: ai-llm
- [PydanticAI](https://ai.pydantic.dev/) — Typed Python agent framework with MCP support · area: ai-llm

## Worth learning next

- Building an MCP server in TypeScript with the official SDK and putting auth and rate limits in front of it like any other API.
- MCP security: tool poisoning and prompt injection, and container sandboxing of servers.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/mcp-vs-traditional-api-architecture
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19b85f9d10fa7401)
