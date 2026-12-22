---
title: "Run Any Agent Harness Under One Interface"
source: "Daily Dose of Data Science"
date: 2026-09-18
topic: ai-engineering
tags: [agent-harness, api-design, server-sent-events, agent-security, coding-agents]
link: "https://blog.dailydoseofds.com/p/run-any-agent-harness-under-one-interface"
gmail_thread: "1a0b5be1e7cb98a5"
---

## Summary

Integrating one agent harness (Codex, Claude Code, Hermes and so on) directly ties a product's backend to its task format, event stream, session model and file handling, and adding a second harness means building all of that again. The issue separates harness routing from model routing, introduces the Unified Harness Protocol (an HTTP contract for tasks, progress events, sessions, files, cancellation and errors) and walks through HarnessRouter, a self-hosted implementation, running the same paper-explainer workflow through two harnesses.

## Key takeaways

- Model routing picks which model serves an inference call while the agent loop stays the same; harness routing picks the runtime that owns the whole task, which changes tools, skills, workspace, permissions and event stream.
- Reasons to support more than one harness: per-feature fit, customers tied to different providers, quota or provider outages, and side-by-side evaluation of cost, latency, tool use and output.
- The protocol mirrors the OpenAI Responses API: POST /v1/responses with input, model and a harness id in metadata; live progress comes as Server-Sent Events with a type and sequence number; follow-ups pass previous_response_id to reuse the session's conversation, working directory and files.
- A session cannot move between harnesses; to hand off, start a new session on the other harness with a summary, next instructions and the needed files, like handing work to another developer.
- Structured errors should distinguish provider failures, permission denials, time limits, missing files and cancellations, and cancellation needs a defined path because local processes and remote jobs stop differently.
- Isolation in the local deployment is per OS user and workspace, not per container; keep provider credentials out of anything agent tools can read, keep app API keys out of browser code, and add TLS beyond loopback.

## Links

- [Run Any Agent Harness Under One Interface](https://blog.dailydoseofds.com/p/run-any-agent-harness-under-one-interface) — The full walkthrough with Docker setup, harness configuration and curl examples. (not read: from issue text)
- [HarnessRouter on GitHub](https://github.com/HarnessRouter/harnessrouter) — Apache-2.0 self-hosted UHP server with the specification, OpenAPI and JSON schemas and conformance tests. (not read: from issue text)

## Packages and tools

- [HarnessRouter](https://github.com/HarnessRouter/harnessrouter) — Self-hosted server that runs Codex, Claude Code, Hermes, Gemini CLI, OpenCode and other harnesses behind one Responses-style API (console, gateway and runner in one Docker image). · area: ai-llm
- [Codex](https://github.com/openai/codex) — Coding agent harness used in the comparison. · area: ai-llm
- [Claude Code](https://github.com/anthropics/claude-code) — Coding agent harness used in the comparison. · area: ai-llm

## Worth learning next

- Designing an adapter layer so product code does not depend on one agent runtime
- Streaming task progress over SSE with sequence numbers and resumable clients in Node.js
- Sandboxing agent workspaces (per-user, per-container) and secret isolation

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/run-any-agent-harness-under-one-interface
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0b5be1e7cb98a5)
