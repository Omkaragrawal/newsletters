---
title: "The Monthly Build - Google Developer Program - September 2026"
source: "Google Developer Program"
date: 2026-09-05
topic: cloud-aws
tags: [google-cloud, llm-routing, cost-optimization, agent-security, mcp]
link: ""
gmail_thread: "1a071025c7a9676b"
---

## Summary

Google's monthly developer roundup for September 2026. Backend-relevant items: model routing in Google Cloud API Gateway (one stable endpoint in front of Gemini, Claude and OpenAI open-weight models), Go 1.27 with generic methods and `encoding/json/v2`, and spend-cap budgets that pause usage on the Gemini API, Gemini Enterprise Agent Platform and Cloud Run based on live usage. It also covers Gemini 3.8 Flash, Chrome 151 DevTools (agent debugging, V8 memory attribution), Flutter 3.47 and Dart 3.13, Antigravity in Gemini Enterprise, and learning posts on zero-trust agents with ADK, the Agent Plugins packaging standard, Chrome DevTools for agents and edge AI on Raspberry Pi.

## Key takeaways

- Put an API gateway with model routing in front of LLM calls so backends can swap models without client changes.
- Spend caps that halt consumption on live usage react faster than billing alerts; use them on LLM APIs and serverless to stop runaway costs (they pause the service, so plan for that failure mode).
- Go 1.27 adds generic methods and a new `encoding/json/v2` in the standard library.
- Agent Plugins is a vendor-neutral directory format for packaging agent skills and MCP servers together.
- Zero-trust agent design (access control, isolating untrusted code) is getting first-class guidance in Google's ADK.

## Links

- All article links in this mail (Gemini 3.8 Flash intro, API Gateway model routing, Go 1.27, spend caps, Sheets canvas, Chrome 151 DevTools, Flutter 3.47 and Dart 3.13, Antigravity for enterprise, Google Play quality requirements, LiteRT and Gemma on Raspberry Pi, zero-trust agents with ADK, Agent Plugins, Chrome DevTools for agents) are Google click-tracking redirects that could not be resolved (not read: from issue text).

## Packages and tools

- [Go](https://go.dev) — Language; 1.27 adds generic methods, `encoding/json/v2`, new modernizers and performance work · area: runtime
- [Google Cloud API Gateway](https://cloud.google.com/api-gateway) — Managed gateway, now with model routing across Gemini, Claude and OpenAI open models · area: ai-llm
- [Cloud Run](https://cloud.google.com/run) — Serverless containers, now supporting spend caps · area: devops-infra
- [Agent Development Kit (ADK)](https://github.com/google/adk-python) — Google's framework for building agents, with zero-trust guidance · area: ai-llm
- [Flutter](https://flutter.dev) — UI toolkit; 3.47 decouples material and cupertino packages and enables Impeller on desktop · area: frontend-ui
- [LiteRT](https://ai.google.dev/edge/litert) — Google's on-device runtime used to run Gemma on Raspberry Pi · area: ai-llm

## Worth learning next

- Compare a cloud gateway's model routing with a self-hosted LiteLLM proxy for a Node.js service.
- Cost guardrails for LLM features: per-tenant quotas, budget caps and graceful degradation when a cap trips.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a071025c7a9676b)
