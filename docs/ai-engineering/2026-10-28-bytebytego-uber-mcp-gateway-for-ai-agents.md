---
title: "How Uber Built A Gateway For AI Agents To Access Tools"
source: "ByteByteGo"
date: 2026-10-28
topic: ai-engineering
tags: [mcp, api-gateway, tool-calling, authorization, case-study]
link: "https://blog.bytebytego.com/p/how-uber-built-a-gateway-for-ai-agents"
gmail_thread: "1a1832724b283ebe"
---

## Summary

Uber teams were each wiring up their own MCP integrations, duplicating work on tool exposure, connections and permissions, and tools were hard to discover. Uber built an MCP Gateway split into a control plane (the MCP Registry, a catalogue of servers and tools with config) and a data plane (the Proxy Gateway, which routes live tool calls). An AutoCrawler workflow on Cadence discovers tools from existing IDL API definitions and from native MCP servers, and the gateway translates MCP JSON-RPC calls into HTTP, gRPC or TChannel requests. The article also covers access control per tool, PII redaction, third-party token exchange, and features that stop a huge catalogue from flooding an agent's context window.

## Key takeaways

- Separate the control plane (registry: catalogue, enable/disable, versioned config) from the data plane (proxy: routing, enforcement, protocol translation).
- AutoCrawler turns existing IDL contracts into MCP tool schemas (with LLM-improved descriptions) and finds native MCP servers via heartbeat metrics plus listTools.
- Newly discovered tools start disabled; the owning team reviews descriptions and enables them, and every change is an approved, reversible diff.
- The gateway refreshes config in memory periodically and builds "virtual MCP servers" per endpoint, so changes need no restart; requests are translated (e.g. JSON args to Protobuf for gRPC) and responses mapped back to MCP results.
- Policies apply per caller type (human, service, agent) down to individual tools, with PII redaction in responses and token exchange for third-party systems like Jira.
- To protect the context window: Omni MCP gives progressive discovery (discover_server, discover_tools, get_tool_schema), Response Projection trims result fields GraphQL-style, and Code Mode lets coding agents handle results as files and shell output.

## Links

- [Designing MCP Gateway: Uber's MCP Management Platform](https://www.uber.com/in/en/blog/designing-mcp-gateway/) — Uber Engineering's own post, the article's main source and the credit under its diagrams. It describes a gateway microservice with an MCP Registry control plane that catalogues servers, tools and owners and a Proxy Gateway data plane that turns MCP calls into HTTP, gRPC or TChannel requests; AutoCrawler registers discovered tools as disabled until owners enable them, and the gateway now fronts over 800 MCP servers and more than 5,000 tools.
- [Introducing the Model Context Protocol](https://www.anthropic.com/news/model-context-protocol) — Anthropic's launch post for MCP, an open standard for secure two-way connections between AI assistants and the systems that hold data. It shipped the specification and SDKs, local MCP server support in the Claude desktop apps and a set of ready-made servers.

## Packages and tools

- [Model Context Protocol](https://modelcontextprotocol.io/) — Open protocol for exposing tools and data to agents; Uber's gateway speaks MCP to agents and translates calls to internal services. · area: ai-llm
- [JSON-RPC 2.0](https://www.jsonrpc.org/specification) — Message format MCP uses for requests and responses between agents and servers. · area: http-networking
- [gRPC](https://grpc.io/) — RPC framework; the proxy converts MCP JSON arguments into Protobuf messages for gRPC back ends. · area: http-networking
- [Protocol Buffers](https://protobuf.dev/) — Schema and serialisation format whose IDL contracts AutoCrawler turns into MCP tool schemas. · area: data-validation
- [Apache Thrift](https://thrift.apache.org/) — IDL and RPC framework used by some Uber services, another source of contracts the crawler reads. · area: http-networking
- [TChannel](https://github.com/uber/tchannel) — Uber's RPC transport protocol, one of the back-end call types the Proxy Gateway translates into. · area: http-networking
- [Cadence](https://github.com/cadence-workflow/cadence) — Uber's workflow orchestration engine that runs AutoCrawler's discovery jobs. · area: devops-infra
- [GraphQL](https://graphql.org/) — Query language whose field-selection idea inspired Response Projection, which trims tool results to the fields an agent asks for. · area: http-networking
- [Jira](https://www.atlassian.com/software/jira) — Third-party tracker reached through token exchange, an example of a non-Uber system behind the gateway. · area: utilities

## Worth learning next

- Building an MCP server in Node.js/TypeScript and putting it behind a gateway with per-tool authorization.
- Generating tool schemas from existing OpenAPI or Protobuf definitions instead of hand-writing them.

## Source

- Issue on the web: https://blog.bytebytego.com/p/how-uber-built-a-gateway-for-ai-agents
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a1832724b283ebe)
