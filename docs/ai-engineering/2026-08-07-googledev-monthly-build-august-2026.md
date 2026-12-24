---
title: "The Monthly Build - Google Developer Program - August 2026"
source: "Google Developer Program"
date: 2026-08-07
topic: ai-engineering
tags: [gemini, antigravity, google-adk, agent-skills, mcp, google-cloud]
link: ""
gmail_thread: "19fd9ff06a0d9fac"
---

## Summary

Richard Seroter's August round-up of Google developer news, heavy on agents. ADK Python 2.5 adds Cloud Run sandboxes for code execution and serving an agent as an MCP server; Google's agent skills repository passes about 90 skills; Antigravity's desktop app and CLI gain queued messages, /effort, custom subagents and stacked slash commands; and AlphaEvolve, a Gemini-based agent for discovering and optimising algorithms, goes GA in Gemini Enterprise. The quick hits cover new Gemini Flash models, Android Bench, Chrome 151 beta, Managed Agents in the Gemini API and GA of Gemini Enterprise Agent Platform services (observability, registry, gateway). Every link in the mail is a c.gle tracking redirect, so the items below come from the issue text.

## Key takeaways

- Isolate agent-generated code: ADK Python 2.5 can run code execution in Cloud Run sandboxes and expose a whole agent as an MCP server, so other tools can call it as a tool.
- Agent platforms are converging on three pieces: observability of agent behaviour, a registry of agents and MCP servers, and a gateway that controls what agents may access.
- Gemini API Managed Agents run long background tasks, connect to remote MCP servers and still call local custom tools.
- New models: Gemini 3.6 Flash (more token-efficient daily driver), 3.5 Flash-Lite (fastest, cheapest 3.5-class, good at agentic work) and 3.5 Flash Cyber (finding and fixing security bugs).
- Chrome 151 beta adds post-quantum cryptography, Rust-based XML parsing, faster WebRTC connections and SPA soft-navigation metrics.
- Token use is a real cost; the issue points to eleven principles for token-efficient software engineering.

## Links

### Builder spotlight

- [ADK Python releases](https://github.com/google/adk-python/releases) — Release log for ADK Python 2.5.0: Cloud Run sandboxed code execution, serving an agent as an MCP server and Live API improvements. (not read: fetch limit)
- [ADK Go](https://github.com/google/adk-go) — New release of the Go Agent Development Kit, mentioned alongside the Python one. (not read: fetch limit)
- Google agent skills repository — Nearly 90 skills for Google products, Cloud architecture, Ads and best practices, to add to an agentic tool; only a tracking link in the mail. (not read: fetch limit)
- Google Antigravity desktop and CLI update — Queued messages, plain-text attachments and /btw side conversations on desktop; /effort, custom subagents and stacked slash commands in the CLI; only a tracking link in the mail. (not read: fetch limit)
- AlphaEvolve GA — Gemini-based agent for creating and optimising algorithms, now generally available in Gemini Enterprise; only a tracking link in the mail. (not read: fetch limit)

### Fast five

- Gemini 3.6 Flash, 3.5 Flash-Lite and 3.5 Flash Cyber announcement — The three new models and what each is for; only a tracking link in the mail. (not read: fetch limit)
- Android Bench update — Revised methodology for measuring LLMs on real Android development tasks, with eight new models on the leaderboard; only a tracking link in the mail. (not read: fetch limit)
- Chrome 151 beta — Security and speed upgrades, including post-quantum crypto and HTML-based media permission controls; only a tracking link in the mail. (not read: fetch limit)
- Managed Agents in the Gemini API — Long-running background tasks, remote MCP servers and local custom tools, with code samples; only a tracking link in the mail. (not read: fetch limit)
- Gemini Enterprise Agent Platform GA — Agent Observability, Agent Registry and Agent Gateway; only tracking links in the mail. (not read: fetch limit)

### Learning and community

- Jetpacker reference app series — Posts on the open-source Android showcase app from Google I/O: on-device intelligence, hybrid inference and system integration; only a tracking link in the mail. (not read: fetch limit)
- Eleven principles for token-efficient software engineering — A community post on spending fewer tokens with coding agents; only a tracking link in the mail. (not read: fetch limit)
- Orchestrating parallel agents with the Antigravity CLI — Walkthrough of dynamic subagents that process data and produce an interactive HTML dashboard; only a tracking link in the mail. (not read: fetch limit)
- The future of Go in the AI era — Essay arguing that "boring" languages like Go become more valuable when agents write much of the code; only a tracking link in the mail. (not read: fetch limit)

## Packages and tools

- [ADK Python](https://github.com/google/adk-python) — Google's Agent Development Kit; 2.5.0 adds Cloud Run sandboxes and agent-as-MCP-server · area: ai-llm
- [ADK Go](https://github.com/google/adk-go) — Go version of the Agent Development Kit, new release · area: ai-llm
- [Google Antigravity](https://antigravity.google/) — Google's agentic IDE and CLI; adds queued messages, /effort, custom subagents · area: ai-llm
- [Gemini API](https://ai.google.dev/) — Gemini models and Managed Agents with remote MCP support · area: ai-llm
- [Cloud Run](https://cloud.google.com/run) — Serverless containers, now usable as ADK code-execution sandboxes · area: devops-infra

## Worth learning next

- Sandboxing agent code execution (Cloud Run, containers, WebAssembly) for a Node.js backend that runs LLM-written code.
- Exposing an existing service or agent as an MCP server.
- Agent gateways and registries as the access-control layer for production agents.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19fd9ff06a0d9fac)
