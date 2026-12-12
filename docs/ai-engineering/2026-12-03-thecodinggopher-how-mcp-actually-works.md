---
title: "How MCP (Model Context Protocol) Actually Works"
source: "The Coding Gopher"
date: 2026-12-03
topic: ai-engineering
tags: [mcp, agents, json-rpc, prompt-injection, tool-calling]
link: "https://thecodinggopher.substack.com/p/how-mcp-actually-works"
gmail_thread: "1a2388f56b0ae8c0"
---

## Summary

A walkthrough of the Model Context Protocol: the M x N integration problem it solves, the host/client/server roles, the three kinds of capability a server exposes, and the JSON-RPC messages that actually travel between them. It closes with the security risks of plugging untrusted servers into a model's context and when MCP is overkill.

## Key takeaways

- MCP turns M apps x N tools integrations into M + N, the same trick the Language Server Protocol used for editors.
- Roles: the host runs the LLM, it creates one client per server, and each server exposes capabilities. Transports are stdio (local subprocess) or Streamable HTTP (remote, SSE streaming, OAuth for auth).
- Servers expose tools (model decides when to call), resources (app decides what to attach, addressed by URI) and prompts (user picks, often slash commands). Clients can offer sampling so a server can borrow the host's model.
- Wire format is JSON-RPC 2.0: `initialize` handshake, `notifications/initialized`, `tools/list`, then `tools/call`. MCP does not replace native tool calling; the host maps MCP tools into the model's tool definitions and routes calls.
- Every tool description and result lands in the model context, so servers are a prompt-injection surface: tool poisoning, injected results, and dangerous read+write tool combos in one session.
- Defences: trusted and version-pinned servers, least-privilege credentials, user confirmation for side effects, and keeping sensitive-read and public-write tools apart. Tool schemas also cost tokens on every request.

## Links

- [How MCP (Model Context Protocol) Actually Works](https://thecodinggopher.substack.com/p/how-mcp-actually-works) — The post itself; it has no outbound content links. It explains the M x N integration problem MCP solves, the host, client and server roles, tools, resources and prompts, the JSON-RPC message sequence from `initialize` to `tools/call`, and the prompt-injection risks of connecting untrusted servers.

## Packages and tools

- [Model Context Protocol](https://modelcontextprotocol.io/) — Open protocol, released by Anthropic in November 2024, for connecting AI hosts to tool and data servers over stdio or Streamable HTTP. · area: ai-llm
- [JSON-RPC 2.0](https://www.jsonrpc.org/specification) — Request, response and notification format MCP uses on the wire. · area: http-networking
- [Language Server Protocol](https://microsoft.github.io/language-server-protocol/) — Editor protocol whose M + N design MCP borrows. · area: utilities
- [JSON Schema](https://json-schema.org/) — Format of each MCP tool's `inputSchema`. · area: data-validation

## Worth learning next

- Write a small MCP server in Node.js (stdio and Streamable HTTP) exposing a read-only Postgres resource.
- OAuth flows for remote MCP servers and how to scope tokens per server.

## Source

- Issue on the web: https://thecodinggopher.substack.com/p/how-mcp-actually-works
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a2388f56b0ae8c0)
