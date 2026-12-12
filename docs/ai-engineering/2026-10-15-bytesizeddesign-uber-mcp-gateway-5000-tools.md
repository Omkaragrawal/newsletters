---
title: "Uber Put 5,000 Tools in Front of Its Agents. Every One Ships Switched Off."
source: "Byte-Sized Design"
date: 2026-10-15
topic: ai-engineering
tags: [mcp, api-gateway, tool-design, case-study, governance]
link: "https://read.bytesizeddesign.com/p/uber-mcp-gateway-5000-tools-switched-off"
gmail_thread: "1a13e0de3fc3c9c5"
---

## Summary

Uber runs more than 800 MCP servers and 5,000 tools behind a single gateway used by hundreds of agent-building teams, and the hard problems were platform ones rather than model ones: ownership, safety, discovery, authorization for agents acting on behalf of people, and reusing thousands of existing services. The gateway is split into a control plane (an MCP registry recording which tools exist, who owns them and whether they are enabled) and a data plane (a proxy that translates MCP calls into HTTP, gRPC or TChannel and back). A crawler running on Uber's workflow engine scans Protobuf and Thrift schemas, has an LLM draft agent-friendly tool descriptions, and registers each tool disabled until its owning team reviews and enables it. The emailed portion ends there; the rest of the article is not included.

## Key takeaways

- This is the API gateway problem again, except the client is a model with a limited context budget, so exposing thousands of tool definitions at once is costly.
- Wrap services you already run instead of asking every team to write new MCP servers; existing IDL schemas are enough to generate tools.
- Separate the control plane (catalogue, ownership, enablement) from the data plane (protocol translation and forwarding).
- Auto-generate tool definitions but keep exposure a human decision: everything ships disabled until the owner reviews it.
- Treat tool description changes as config diffs that need owner approval and can be rolled back, since descriptions drive agent behaviour.
- Hand-written MCP servers are discovered through heartbeats and registered the same way, also disabled by default.

## Links

- [Cadence](https://cadenceworkflow.io/) — Home page of Uber's open-source workflow engine, which runs long-lived, fault-tolerant processes written as ordinary Go, Java or Python code and keeps each run's history so it can resume after failures; the article says the tool-drafting crawler runs on it.

## Packages and tools

- [Cadence](https://cadenceworkflow.io/) — Durable workflow engine that runs Uber's AutoCrawler on a cron schedule. · area: messaging-queues
- [Model Context Protocol](https://modelcontextprotocol.io) — Protocol agents use to discover and call tools; Uber's gateway speaks MCP to agents and translates calls to existing services. · area: ai-llm
- [Protocol Buffers](https://protobuf.dev) — Schema format whose IDL files the crawler parses for method names, request and response types and doc comments. · area: data-validation
- [Apache Thrift](https://thrift.apache.org) — The other IDL and RPC framework whose schemas feed tool generation. · area: http-networking
- [gRPC](https://grpc.io) — One of the backend protocols the proxy gateway translates MCP calls into. · area: http-networking
- [TChannel](https://github.com/uber/tchannel) — Uber's RPC protocol, also supported as a target by the proxy gateway. · area: http-networking
- [JSON-RPC 2.0](https://www.jsonrpc.org/specification) — Message format MCP uses; schemas are translated into MCP-compatible JSON-RPC tool definitions. · area: http-networking

## Worth learning next

- Prototype an MCP proxy in Node.js that generates tools from an existing OpenAPI or gRPC definition and keeps an allow-list of enabled tools.
- Look at how to scope agent authorization (on-behalf-of tokens, per-tool permissions) when an agent calls internal APIs for a user.

## Source

- Issue on the web: https://read.bytesizeddesign.com/p/uber-mcp-gateway-5000-tools-switched-off
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a13e0de3fc3c9c5)
