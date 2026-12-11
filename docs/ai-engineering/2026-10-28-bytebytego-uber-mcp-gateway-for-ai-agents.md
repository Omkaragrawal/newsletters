---
title: "How Uber Built A Gateway For AI Agents To Access Tools"
source: "ByteByteGo"
date: 2026-10-28
topic: ai-engineering
tags: [mcp, api-gateway, tool-calling, authorization, case-study]
link: "https://blog.bytebytego.com/p/how-uber-built-a-gateway-for-ai-agents"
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

## Worth learning next

- Building an MCP server in Node.js/TypeScript and putting it behind a gateway with per-tool authorization.
- Generating tool schemas from existing OpenAPI or Protobuf definitions instead of hand-writing them.
