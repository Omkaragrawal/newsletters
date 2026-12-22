---
title: "The Complete API Protocol Guide for the AI Era"
source: "System Design Nuggets"
date: 2026-10-08
topic: backend-apis
tags: [rest, api-design, streaming, sse, system-design-interview]
link: "https://designgurus.substack.com/p/the-complete-api-protocol-guide-for"
gmail_thread: "1a118eba88185e25"
---

## Summary

A guide to ten API and communication protocols (REST and GraphQL through WebSockets, MCP and HTTP/3) framed around why AI workloads (token streaming, agent tool loops, real-time voice, large vector search) don't fit the web era's short request-response model. The email covers the motivation and the first protocol, REST, in detail before cutting off.

## Key takeaways

- AI workloads make streaming the norm, need long-lived connections, a standard way for agents to call tools, and binary efficiency at high token volumes.
- REST maps HTTP methods to CRUD on URL-named resources and is stateless by design, which is what makes it horizontally scalable.
- REST's weak spots: over-fetching, under-fetching across normalised resources (several calls for one page), and no natural fit for operations that take seconds and arrive incrementally.
- Split by role: keep the management API (create agents, list history, configure tools) on REST; serve token-streaming inference over SSE or WebSocket.

## Links

- [The Complete API Protocol Guide for the AI Era](https://designgurus.substack.com/p/the-complete-api-protocol-guide-for) — The post itself; the email has no outbound content links.

## Worth learning next

- SSE vs WebSocket for streaming LLM responses from a Node.js API.
- Model Context Protocol (MCP) transports and how they differ from plain REST tool calls.

## Source

- Issue on the web: https://designgurus.substack.com/p/the-complete-api-protocol-guide-for
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a118eba88185e25)
