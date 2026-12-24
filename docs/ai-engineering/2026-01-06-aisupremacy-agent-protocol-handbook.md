---
title: "The Agent Protocol Handbook"
source: "AI Supremacy"
date: 2026-01-06
topic: ai-engineering
tags: [mcp, agent-protocols, a2a, agent-payments, ai-agents, ai-security]
link: "https://www.ai-supremacy.com/p/the-agent-protocol-handbook-2026"
gmail_thread: "19b92e184a0d9437"
---

## Summary

A long guest guide by Hodman Murad on the protocols that let agents act, as of January 2026. It opens with a cheat sheet (MCP, function calling and agents.json for tools and data; A2A, ACP and OASF for agent-to-agent work; Agent Protocol and AP2 for APIs and commerce), then goes deep on two layers. MCP is the context and action layer, now donated to the new Agentic AI Foundation (AAIF): hosts, clients and isolated servers talking JSON-RPC, deployable locally, remotely or hybrid. AP2 is Google's payment layer: a chain of signed Intent, Cart and Payment mandates that gives an auditable trail from a user's instruction to a settled transaction. It ends with each protocol's limits and open problems such as agent identity, liability and goal hijacking.

## Key takeaways

- MCP has three parts: hosts (the AI app), clients (one connection per server) and servers (small processes exposing tools); servers are isolated from each other and keep credentials such as API keys out of the model entirely.
- Each MCP call is a structured JSON-RPC request (`tools/call` with name and arguments), which makes every action loggable and lets the server enforce business rules, for example limiting queries to approved data or hours.
- Build an MCP server once and any MCP-compatible client can use it, turning N custom integrations per tool into one; competition shifts to model quality and orchestration.
- Choose deployment by data sensitivity: local servers for regulated data, remote for shared tools, hybrid for most enterprises.
- MCP limits: connection negotiation per server, overhead on high-frequency calls, a young spec (the November 2025 release added Client ID Metadata Documents to simplify OAuth), and audit logging that depends on the implementation.
- AP2 splits a purchase into an Intent Mandate (signed goal and limits), a Cart Mandate (exact items and price, checked against budget policy before paying) and a Payment Mandate (signed proof of execution), giving authorization, authenticity and accountability.
- AP2 records who asked for a payment but not who is liable for an agent's mistake; goal hijacking (OWASP's ASI01 for agentic apps) can produce a validly signed mandate for the wrong recipient, so keep human approval thresholds for high-value carts.
- OpenAI's Agentic Commerce Protocol is meant to interoperate with AP2, and the x402 extension uses HTTP 402 Payment Required for per-call crypto payments.

## Links

### The protocols

- [Model Context Protocol](https://modelcontextprotocol.io/docs/getting-started/intro) — The official introduction: an open standard, likened to USB-C, for connecting AI apps to data sources, tools and workflows, supported by Claude, ChatGPT, VS Code, Cursor and others.
- [A2A (Agent2Agent)](https://a2a-protocol.org/latest/) — Protocol for agents from different vendors to discover each other, talk and hand off tasks; summary from the guide. (not read: failed)
- [ACP (Agent Communication Protocol)](https://agentcommunicationprotocol.dev/introduction/welcome) — Protocol for messaging and state in long-running agent tasks; summary from the guide. (not read: failed)
- [OASF (Open Agentic Schema Framework)](https://github.com/agntcy/oasf) — Schema for describing an agent's skills and costs so other agents can find and use it; summary from the guide. (not read: failed)
- [Announcing the Agent Payments Protocol (AP2)](https://cloud.google.com/blog/products/ai-machine-learning/announcing-agents-to-payments-ap2-protocol) — Google's launch post: an open protocol, extending A2A and MCP, in which cryptographically signed Intent and Cart mandates authorise agent payments, backed by more than 60 partners.
- [Agentic AI Foundation](https://aaif.io/) — The foundation formed in December 2025 to steward open agent standards, with MCP as a founding project; summary from the guide. (not read: failed)

### More from the author

- [How Netflix does data reliability](https://www.thedataletter.com/p/how-netflix-does-data-reliability) — The author's piece on Netflix's approach to data reliability. (not read: failed)
- [Who owns data quality, anyway?](https://www.thedataletter.com/p/who-owns-data-quality-anyway) — On assigning ownership for data quality across teams. (not read: failed)
- [How to detect model drift when you can't measure performance](https://www.thedataletter.com/p/how-to-detect-model-drift-when-you) — On spotting drift without ground-truth labels. (not read: failed)
- [Bad data's hidden toll](https://www.thedataletter.com/p/bad-datas-hidden-toll) — On the costs bad data causes downstream. (not read: failed)

## Packages and tools

- [Model Context Protocol SDKs](https://modelcontextprotocol.io/) — Official Python and TypeScript SDKs for building MCP servers and clients · area: ai-llm
- [goose](https://github.com/block/goose) — Block's open-source agent framework, mentioned as an AAIF-stewarded project · area: ai-llm
- [Google AI Studio](https://aistudio.google.com/) — Where the guide demos Gemini tool calls to Calendar and Sheets as the precursor to AP2 mandates · area: ai-llm

## Worth learning next

- Build a small MCP server in TypeScript that wraps one internal API, keep its credentials server-side, and log each `tools/call`.
- Map the AP2 mandate chain onto payment flows you've built (intent, cart, settlement, webhook receipt) to see where signatures and policy checks would sit.
- Read the OWASP Top 10 for Agentic Applications, starting with goal hijacking, before giving an agent any payment or write access.

## Source

- Issue on the web: https://www.ai-supremacy.com/p/the-agent-protocol-handbook-2026
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19b92e184a0d9437)
