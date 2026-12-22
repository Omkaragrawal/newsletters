---
title: "MCP vs API: What They Are, How They Work, and When to Use Each"
source: "System Design Nuggets"
date: 2026-09-18
topic: backend-apis
tags: [mcp, api-design, json-rpc, agent-security, grpc]
link: "https://designgurus.substack.com/p/mcp-vs-api-what-they-are-how-they"
gmail_thread: "1a0b2aa4dc7c6f4b"
---

## Summary

A first-principles comparison of APIs (REST, GraphQL, gRPC) and the Model Context Protocol. APIs are contracts consumed by developers who read docs and write static calls; MCP is a self-describing JSON-RPC 2.0 protocol that lets an AI host discover tools, resources and prompts at runtime and call them through a standard interface. The article walks through MCP's handshake, six differences, when to choose each, and security and operational concerns, concluding that most systems layer MCP servers over existing APIs.

## Key takeaways

- MCP flow: initialize (server returns protocol version and capabilities), tools/list (names, descriptions and JSON Schema inputs), tools/call, resources/read for read-only data, plus streaming and sampling; transports are stdio for local servers and HTTP-based transports for remote ones.
- The core difference is discovery: an API caller must know the endpoints in advance, while an MCP client asks what is available; a new tool on the server is usable without changing agent code.
- REST is stateless and scales horizontally; MCP sessions are stateful (an open transaction, a working directory), which helps multi-step workflows but makes connection management and horizontal scaling harder.
- Keep direct API calls for traditional software, fine-grained control, fixed interaction patterns, hot paths (gRPC has lower overhead than going through a model) and public integrations; use MCP for agents that pick tools at runtime across many services.
- The usual architecture is APIs at the service layer and MCP servers wrapping them at the AI layer (a GitHub MCP server translating tool calls into GitHub REST calls); a service used by both humans and agents can expose both.
- MCP adds prompt injection through retrieved content as an attack path: validate inputs, allowlist tools per context, apply least privilege and require confirmation for destructive tools (delete, send, purchase).
- Tool descriptions are part of the interface: one that is ambiguous to a human is ambiguous to a model.

## Links

- [MCP vs API: What They Are, How They Work, and When to Use Each](https://designgurus.substack.com/p/mcp-vs-api-what-they-are-how-they) — The full comparison across mechanism, differences, use cases, security and implementation effort. (not read: from issue text)

## Packages and tools

- [Model Context Protocol](https://modelcontextprotocol.io/) — Open JSON-RPC 2.0 protocol for connecting AI hosts to tools, resources and prompts; SDKs in TypeScript, Python and more. · area: ai-llm
- [gRPC](https://grpc.io/) — Protocol Buffers over HTTP/2 for fast internal service calls. · area: http-networking
- [GraphQL](https://graphql.org/) — Single-endpoint query language that avoids over- and under-fetching. · area: http-networking

## Worth learning next

- Building an MCP server in TypeScript that wraps an existing REST service
- Session handling and scaling for stateful MCP servers behind a load balancer
- Tool allowlists and confirmation flows for destructive agent actions

## Source

- Issue on the web: https://designgurus.substack.com/p/mcp-vs-api-what-they-are-how-they
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0b2aa4dc7c6f4b)
