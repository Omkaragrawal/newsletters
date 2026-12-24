---
title: "EP208: Load Balancer vs API Gateway"
source: "ByteByteGo"
date: 2026-03-28
topic: system-design
tags: [load-balancing, api-gateway, grpc, jwt, mcp, linux]
link: "https://blog.bytebytego.com/p/ep208-load-balancer-vs-api-gateway"
gmail_thread: "19d35167bd0f4b21"
---

## Summary

ByteByteGo's weekly refresher covers five short explainers: how a load balancer differs from an API gateway, the parts of the Model Context Protocol, REST versus gRPC, session-based versus JWT authentication, and a cheat sheet of the Linux commands engineers use most. It also points to a video on 12 Claude Code features. Each piece is a compact comparison meant for quick review before design discussions or interviews.

## Key takeaways

- A load balancer only distributes traffic (health checks, failover, L4 by IP/port or L7 by HTTP content); an API gateway controls what gets through (auth, rate limiting, aggregation, request/response transformation, observability). In production the gateway usually sits in front and a load balancer spreads traffic across each service's instances.
- MCP is client-server: a host app runs the MCP client, MCP servers wrap external systems; client primitives are Roots and Sampling, server primitives are Prompts, Resources and Tools.
- REST vs gRPC: JSON and resource URLs with good HTTP caching and browser support, versus binary Protobuf, method calls, a shared `.proto` contract with code generation, and four call types (unary, server, client and bidirectional streaming), but limited browser support (gRPC-Web).
- Sessions keep state on the server (easy revocation, but a session store to run); JWTs put state in a signed token (stateless servers that scale horizontally, at the cost of harder revocation).
- About 20 Linux commands cover most incident work: grep/awk/sort/diff for logs, ss/ip/curl for networking, ps/top/df/free for system health.

## Packages and tools

- [gRPC](https://grpc.io/) — RPC framework using Protobuf contracts and HTTP/2 streaming. · area: http-networking
- [Protocol Buffers](https://protobuf.dev/) — Binary serialization format and schema language behind gRPC. · area: http-networking
- [Model Context Protocol](https://modelcontextprotocol.io/) — Open standard for connecting AI hosts to tools and data through MCP servers. · area: ai-llm
- [Claude Code](https://github.com/anthropics/claude-code) — Anthropic's terminal coding agent, subject of the issue's video. · area: ai-llm

## Worth learning next

- Where to put auth, rate limiting and routing in a Node.js microservice stack (API gateway such as AWS API Gateway or Kong versus an ALB/NLB).
- JWT revocation strategies (short expiry plus refresh tokens, deny lists) versus server-side sessions in Redis.
- When to adopt gRPC between internal services while keeping REST for public APIs.

## Source

- Issue on the web: https://blog.bytebytego.com/p/ep208-load-balancer-vs-api-gateway
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19d35167bd0f4b21)
