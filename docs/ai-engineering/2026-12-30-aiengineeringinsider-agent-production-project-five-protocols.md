---
title: "The AI Agent Production Project That Puts You in the Top 1% of AI Engineers"
source: "AI Engineering Insider"
date: 2026-12-30
topic: ai-engineering
tags: [agent-protocols, mcp, a2a, agent-skills, agents-md, agent-payments]
link: "https://aiengineeringinsider.substack.com/p/the-ai-agent-production-project-that"
gmail_thread: "1a2c3b365da975c5"
---

## Summary

A hands-on build of one travel agent that uses five open agent standards, each answering one question: AGENTS.md (repo rules), Agent Skills (how we do this task), MCP (which tools and data), A2A (asking another company's agent) and payments via AP2 and x402 (who approved a purchase and how money moves). It runs on a small local model (Qwen3 1.7B in Ollama) against live public data (GSA hotel limits, aviationweather.gov forecasts, OpenStreetMap hotels) with mock payments by default. The free part covers setup and layers 1 to 3 with code; A2A, payments, evaluation and source code are behind a paid coupon section.

## Key takeaways

- If a step must always happen, do it in code, not in the prompt: the small model kept skipping the note-format file, so code now injects it, and code (not the model) writes every fact in the brief.
- The most useful AGENTS.md section is Limits, the things an agent can't infer: don't raise the budget to pass a test, money is integer cents, never retry a payment after an error, never log keys; the nearest AGENTS.md to edited code wins in a monorepo.
- Skills load in three stages (catalogue of names and descriptions, full SKILL.md, extra files) so 40 skills cost little; the file loader must refuse paths outside the skill folder, or a bad skill can read `../../.env`.
- In MCP tools, raise `ToolError` with an actionable message ("first_night must be YYYY-MM-DD") because a normal exception is hidden from the model; and match names exactly in lookup data, since taking the first row returned a wrong city's rate and "Denver / Aurora" broke naive matching.
- The July 2026 MCP release removed the handshake and session: each request carries its protocol version and client info in `_meta`, so two server copies answer the same raw request with no session ID and a plain load balancer suffices, no sticky sessions.
- Payments are the most fragmented layer: AP2 went to the FIDO Alliance, x402 to its own Linux Foundation-hosted foundation, ACP stays with Stripe, OpenAI and Meta; MCP, A2A, AGENTS.md and (since October 2026) Agent Skills sit in the Agentic AI Foundation. Pin versions (mcp 2.4.1, a2a-sdk 1.4.1, x402 2.32.0): FastMCP is now MCPServer, and the PyPI package named ap2 is unrelated.

## Links

- Agent Protocol (book) — The author's book on agent protocols that this project accompanies. (not read: from issue text; redirect-only link)
- Agentic AI Foundation — Linux Foundation project that now hosts MCP, A2A, AGENTS.md and Agent Skills. (not read: from issue text; redirect-only link)
- AP2 at the FIDO Alliance — Google's agent payments protocol, handed to the FIDO Alliance. (not read: from issue text; redirect-only link)
- x402 foundation — Coinbase's HTTP 402 payment protocol, given to its own foundation under the Linux Foundation. (not read: from issue text; redirect-only link)
- ACP (Agentic Commerce Protocol) — Checkout protocol from Stripe, OpenAI and Meta, still run by its makers. (not read: from issue text; redirect-only link)
- OpenStreetMap usage policy — The public service's rules: contact email, at most one request per second per app, and a required cache. (not read: from issue text; redirect-only link)
- AGENTS.md format — The plain-Markdown convention for coding-agent instructions, with no required fields, used by over 60,000 projects. (not read: from issue text; redirect-only link)
- Agent Skills specification — The SKILL.md format, which needs only a name and description header. (not read: from issue text; redirect-only link)
- MCP July 2026 release — The spec revision that made the protocol stateless. (not read: from issue text; redirect-only link)

## Packages and tools

- [mcp](https://pypi.org/project/mcp/) — Python MCP SDK; in 2.4.1 FastMCP is renamed MCPServer and old imports fail. · area: ai-llm
- [a2a-sdk](https://pypi.org/project/a2a-sdk/) — Python SDK for the Agent2Agent protocol, used for the separate hotel partner agent (1.4.1). · area: ai-llm
- [x402](https://pypi.org/project/x402/) — Python library for HTTP 402 payments, used for a one-cent paid API with a mock or testnet facilitator (2.32.0). · area: ai-llm
- [Ollama](https://ollama.com/) — Local model runner serving Qwen3 1.7B through an OpenAI-compatible API. · area: ai-llm
- [Streamlit](https://streamlit.io/) — Python UI framework used for the agent's front end. · area: frontend-ui

## Worth learning next

- Add an AGENTS.md with a Limits section and a skill folder with a path-safe loader to one of your Node.js repos.
- Stateless MCP servers behind a plain load balancer, and returning actionable tool errors to the model.

## Source

- Issue on the web: https://aiengineeringinsider.substack.com/p/the-ai-agent-production-project-that
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a2c3b365da975c5)
