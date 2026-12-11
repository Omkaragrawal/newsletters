---
title: "Uber Put 5,000 Tools in Front of Its Agents. Every One Ships Switched Off."
source: "Byte-Sized Design"
date: 2026-10-15
topic: ai-engineering
tags: [mcp, api-gateway, tool-design, case-study, governance]
link: "https://read.bytesizeddesign.com/p/uber-mcp-gateway-5000-tools-switched-off"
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

## Worth learning next

- Prototype an MCP proxy in Node.js that generates tools from an existing OpenAPI or gRPC definition and keeps an allow-list of enabled tools.
- Look at how to scope agent authorization (on-behalf-of tokens, per-tool permissions) when an agent calls internal APIs for a user.
