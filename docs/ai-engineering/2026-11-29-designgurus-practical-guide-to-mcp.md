---
title: "From APIs to AI Tools: A Practical Guide to MCP"
source: "System Design Nuggets"
date: 2026-11-29
topic: ai-engineering
tags: [mcp, agents, json-rpc, tool-calling, apis]
link: "https://designgurus.substack.com/p/model-context-protocol-a-backend"
gmail_thread: "1a227b1b312c1e73"
---

## Summary

A backend-oriented crash course on the Model Context Protocol: the N x M integration problem it removes, the host/client/server roles, the JSON-RPC 2.0 wire format and how MCP relates to function calling and REST. It describes the protocol as of the stateless 2026-07-28 specification, which dropped sessions and the initialization handshake. (The email cuts off partway through; the rest is on the web post.)

## Key takeaways

- MCP turns N apps x M systems integrations into N + M: each app implements a client once, each system a server once (same idea as USB or LSP, and it borrows LSP's JSON-RPC framing).
- The host (the AI app) is the security boundary; it runs one client per server, so servers never see each other or the whole conversation. The model never talks MCP directly.
- MCP sits under function calling: the client discovers tools, converts them into the model's function definitions and routes the model's calls back to the right server.
- Versus REST: runtime discovery with model-oriented descriptions, one uniform calling convention, and results as content blocks that drop straight into context. Many servers are thin wrappers over existing REST APIs.
- In the 2026-07-28 spec each request carries protocol version, client info and client capabilities in `params._meta`, so any server instance can handle it statelessly; results carry `resultType` (`complete` or `input_required`) plus text `content` and optional `structuredContent`.
- Spec milestones: Streamable HTTP replaced HTTP+SSE (2025-03), elicitation and structured output (2025-06), tasks and URL-mode elicitation (2025-11), MCP Apps extension (2026-01), donation to the Linux Foundation's Agentic AI Foundation (2025-12).

## Links

- [From APIs to AI Tools: A Practical Guide to MCP](https://designgurus.substack.com/p/model-context-protocol-a-backend) — The article itself, which has no outbound links. The free part explains the N x M integration problem, the host, client and server roles, how MCP relates to function calling and REST, and the start of the JSON-RPC wire format; the lifecycle, Python examples, authorization and security sections are for paid subscribers.

## Packages and tools

- [Model Context Protocol](https://modelcontextprotocol.io/) — Open protocol, built on JSON-RPC 2.0, for connecting AI applications to tools, resources and prompts; the article describes the stateless 2026-07-28 spec and the Streamable HTTP and stdio transports. · area: ai-llm

## Worth learning next

- Build a small MCP server in TypeScript with the official SDK over Streamable HTTP, wrapping an existing REST service.
- MCP authorization with OAuth 2.1 (server as resource server) and the main MCP security threats such as tool poisoning and prompt injection through tool results.

## Source

- Issue on the web: https://designgurus.substack.com/p/model-context-protocol-a-backend
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a227b1b312c1e73)
