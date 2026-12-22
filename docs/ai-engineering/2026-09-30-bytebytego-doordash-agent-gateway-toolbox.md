---
title: "How DoorDash Built a Toolbox for AI Agents"
source: "ByteByteGo"
date: 2026-09-30
topic: ai-engineering
tags: [mcp, agent-gateway, oauth, authorization, observability]
link: "https://blog.bytebytego.com/p/how-doordash-built-a-toolbox-for"
gmail_thread: "1a0f2f69d32ea3a8"
---

## Summary

Explains DoorDash's Agent Gateway, a shared layer that sits between AI agents and 200+ MCP servers. MCP standardises `tools/list` and `tools/call`, but not who may call which tool, whose credentials are used or how usage is monitored. The gateway splits into a proxy (data plane: authenticate, authorize per tool, rate limit, inject credentials, forward, emit events) and a registry (control plane: servers, owners, auth modes, policies, curated catalogs). It supports four credential modes, handles per-user OAuth mid-call via MCP elicitation, curates tools into bundles with filters and namespacing, and is onboarded through self-service. Opens with a sponsor block.

## Key takeaways

- Keep raw downstream credentials (vendor keys, OAuth refresh tokens) out of agents; the gateway injects them per request so they can be rotated, audited and revoked centrally.
- Separate "who is calling" (caller identity) from "what credential the downstream needs" (service identity, gateway-held token, per-user OAuth, or a team service principal with short-lived credentials).
- Authorize per tool and per context (agent, user, environment, read vs write), not per server; never put security decisions in prompts.
- Authorize again at execution time: a tool appearing in discovery does not mean a call is allowed.
- Show agents a small curated catalog (bundles plus filters, stable names, namespacing) instead of every tool a server offers; fewer similar choices improve tool selection.
- When user authorization is missing, pause the call and prompt via elicitation, or return a structured "authorization required" response with a connect URL for clients that can't.
- Emit a structured event per call (server, tool, bundle, owner, identities, auth result, status, timing, sizes) so security, platform and tool owners can each answer their questions.

## Links

- [How DoorDash Built a Toolbox for AI Agents](https://blog.bytebytego.com/p/how-doordash-built-a-toolbox-for) — the post itself; the reference to DoorDash's own write-up was a tracking redirect that could not be resolved.

## Packages and tools

- [Model Context Protocol](https://modelcontextprotocol.io/) — Open protocol for exposing tools to agents via `tools/list` and `tools/call`. · area: ai-llm

## Worth learning next

- OAuth token exchange and delegated, short-lived agent credentials.
- Building an MCP proxy in Node.js with per-tool policy checks.

## Source

- Issue on the web: https://blog.bytebytego.com/p/how-doordash-built-a-toolbox-for
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0f2f69d32ea3a8)
