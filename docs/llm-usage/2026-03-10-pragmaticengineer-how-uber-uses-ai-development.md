---
title: "How Uber uses AI for development: inside look"
source: "The Pragmatic Engineer"
date: 2026-03-10
topic: llm-usage
tags: [coding-agents, mcp, background-agents, ai-adoption, ai-spend, case-study]
link: "https://newsletter.pragmaticengineer.com/p/how-uber-uses-ai-for-development"
gmail_thread: "19cd939e25bfe0b6"
---

## Summary

A write-up of a Pragmatic Summit talk by Uber principal engineer Ty Smith and engineering director Anshu Chada on how Uber built an internal "AI stack" for its roughly 3,000-person tech org. The layers are an internal AI platform on Michelangelo (with a model gateway), internal context (code, docs, Slack, Jira) as agent memory, industry agents (Claude Code, Copilot, Codex, Cursor), specialised agents, and enablement for cost and education. The email covers the MCP Gateway, Uber Agent Builder and the AIFX CLI, and the shift to parallel agents; the rest (Minion background agents, review and test tools, challenges and numbers) is summarised in the intro and paywalled in full.

## Key takeaways

- Uber's stated goal is to push toil to AI (upgrades, migrations, trivial bug fixes) so engineers do creative work, and it found that raised satisfaction rather than just output.
- A central MCP gateway can expose any internal Thrift, Protobuf or HTTP endpoint as an MCP server through config, fronts third-party MCP servers too, and puts auth, telemetry and logging in one place, with a registry and a sandbox for trying servers.
- A company CLI (AIFX) solves fleet problems for AI tools: provisioning agents, rolling out updates and better default settings, discovering MCP servers and starting background tasks.
- Workflows move from one agent in the IDE to many parallel background agents, because waiting on one agent invites starting another; that creates compute, review-load and cost pressure.
- More AI code means more review noise, so Uber built Code Inbox (smart PR routing), uReview (high-signal AI review comments), Autocover (5,000+ generated unit tests a month) and Shepherd (large migrations end to end).
- Numbers: 92% of developers use agents monthly, 31% of code is AI-authored and 11% of PRs are opened by agents, while AI costs are up 6x since 2024, so token-cost optimisation is now a priority.
- Adoption was slower than expected; engineers sharing wins with peers worked better than top-down mandates.

## Links

- [Uber's AI infra, from the inside](https://newsletter.pragmaticengineer.com/p/ubers-ai-infra-from-the-inside) — A later Pragmatic Engineer piece on the same stack; see the note from 2026-10-14. (not read: fetch limit)
- [Apache Thrift](https://thrift.apache.org/) — The RPC framework Uber uses widely for backend service calls, which the MCP gateway can wrap. (not read: fetch limit)
- [Protocol Buffers](https://protobuf.dev/) — Google's serialization format, the other protocol behind Uber's internal endpoints. (not read: fetch limit)

## Packages and tools

- [Claude Code](https://github.com/anthropics/claude-code) — Anthropic's terminal coding agent, one of the industry agents Uber supports. · area: ai-llm
- [OpenAI Codex CLI](https://github.com/openai/codex) — OpenAI's coding agent, also supported internally. · area: ai-llm
- [Model Context Protocol](https://github.com/modelcontextprotocol/modelcontextprotocol) — The protocol Uber's gateway standardises on for connecting agents to internal services. · area: ai-llm

## Worth learning next

- Building a small MCP gateway in Node.js that wraps existing REST or gRPC endpoints with central auth and logging.
- Measuring AI coding impact and cost per team (token spend per merged PR, AI-authored share of code).

## Source

- Issue on the web: https://newsletter.pragmaticengineer.com/p/how-uber-uses-ai-for-development
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19cd939e25bfe0b6)
