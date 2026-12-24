---
title: "Vibe coding goes fully native"
source: "The New Stack"
date: 2026-05-23
topic: llm-usage
tags: [digest, mcp, agent-security, gemini, opentelemetry, supply-chain-security]
link: ""
gmail_thread: "19e54f0866b977ab"
---

## Summary

The New Stack weekly update #521 covers a week dominated by Google I/O and the Open Source Summit North America. Google launched Gemini 3.5 Flash (claimed to beat GPT-5.5 and Claude Opus 4.7 on most benchmarks at under half the price), reworked its AI subscriptions around compute-based metering, opened Android Studio to GPT and Claude, added vibe-coded native Android apps to AI Studio and announced WebMCP as a Chrome 149 origin trial. Anthropic news included Andrej Karpathy joining the Claude pre-training team, MCP tunnels and self-hosted sandboxes, and a Claude Code agent view for managing many sessions. From the summit: AI security readiness is now the top barrier to enterprise AI adoption, OpenTelemetry graduated in the CNCF, OpenSSF added members and Valkey 9.1 shipped with vector search.

## Key takeaways

- "Living off the agent" is a new attack pattern: instead of dropping malware, attackers abuse trusted MCP servers and agent workflows already inside the enterprise to move data out, so agent tool access needs the same scrutiny as service accounts.
- Enterprise agent infrastructure is moving private: MCP tunnels and self-hosted sandboxes let agents reach internal tools without exposing them publicly.
- Concern about AI security readiness has nearly tripled since 2024 (Linux Foundation State of Tech Talent report) and now leads the list of AI adoption blockers.
- WebMCP lets a website expose functions directly to browser agents, an alternative to agents scraping and clicking through UI.
- OpenTelemetry's graduation signals it is the default telemetry standard, now including AI workloads; instrument new services with it rather than vendor SDKs.
- Valkey 9.1 adds up to 10% memory savings, database-level ACLs and built-in vector search, which matters if you run Redis-compatible caches.
- The Ably interview argues long-running agents break plain HTTP request/response and need durable sessions that survive disconnects.

## Links

### TNS essential reads

- [Anthropic debuts MCP tunnels and self-hosted sandboxes](https://thenewstack.io/anthropic-mcp-tunnels-sandboxes/) — Code with Claude London launch of private connectivity and self-hosted sandboxes for enterprise agents. (not read: fetch limit)
- [I buried 20 problems in a fake P&L to see if Claude found them](https://thenewstack.io/claude-small-business-test/) — Hands-on test of Claude for Small Business connectors (QuickBooks, Canva, Gmail) on a financial audit with planted errors. (not read: fetch limit)
- [Living off the agent: the new tactic hijacking enterprise AI](https://thenewstack.io/agentic-ai-spy-game/) — How attackers exploit MCP servers and trusted agent workflows to steal data. (not read: fetch limit)

### Google I/O and Open Source Summit

- [Google's Gemini 3.5 Flash beats the frontier models](https://thenewstack.io/googles-gemini-3-5-flash-beats-the-frontier-models/) — Gemini 3.5 Flash benchmark and pricing claims against GPT-5.5 and Claude Opus 4.7. (not read: fetch limit)
- [Google now lets developers use GPT and Claude in Android Studio](https://thenewstack.io/google-gpt-and-claude-android-studio/) — Android Studio opens its AI features to OpenAI and Anthropic models alongside Gemini. (not read: fetch limit)
- [OpenTelemetry graduates into the AI infrastructure era](https://thenewstack.io/opentelemetry-hits-general-availability/) — CNCF graduation of OpenTelemetry and its role as core telemetry for AI workloads. (not read: fetch limit)

## Packages and tools

- [Valkey](https://github.com/valkey-io/valkey) — Open-source Redis fork; 9.1 adds memory savings, database-level ACLs and built-in vector search. · area: databases-orms
- [OpenTelemetry](https://opentelemetry.io/) — Vendor-neutral telemetry standard, now a graduated CNCF project. · area: observability
- [Gemini 3.5 Flash](https://deepmind.google/models/gemini/) — Google's new fast model announced at I/O 2026. · area: ai-llm
- [Ably](https://ably.com/) — Realtime messaging platform pitching durable sessions for long-running AI agents. · area: messaging-queues

## Worth learning next

- Threat-modelling MCP servers your agents use (data exfiltration paths, least-privilege tokens)
- Durable sessions vs plain HTTP for long-running agent work (resumable streams, websockets, pub/sub)
- OpenTelemetry tracing for Node.js services, including LLM calls

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19e54f0866b977ab)
