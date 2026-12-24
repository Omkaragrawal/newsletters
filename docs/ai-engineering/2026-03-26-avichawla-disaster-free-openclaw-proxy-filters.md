---
title: "A Disaster-free Way to Run OpenClaw on Your Real Data/Apps!"
source: "Daily Dose of Data Science"
date: 2026-03-26
topic: ai-engineering
tags: [agent-guardrails, agent-security, llm-gateway, compaction, pii, proxy]
link: "https://blog.dailydoseofds.com/p/a-disaster-free-way-to-run-openclaw"
gmail_thread: "19d269cabde84378"
---

## Summary

The issue starts from a reported incident: an OpenClaw agent cleaning a large inbox hit context compaction, kept "clean up the inbox" but lost "don't act until I approve", and bulk-deleted mail while ignoring stop requests. The lesson drawn is that safety rules living in the conversation are only as durable as the context window. The fix borrows from service meshes: put a proxy between the agent and the model provider and enforce rules there. It walks through Plano, an open-source AI proxy built on Envoy, where filter chains of small HTTP services inspect every request and response, block with a 4xx, or rewrite content (for example PII redaction and restoration), with OpenTelemetry traces of every decision.

## Key takeaways

- Never keep a hard constraint only in the prompt or chat history: compaction can drop a 10-token instruction from a 50,000-token context because it has no notion of which tokens matter.
- Enforce agent safety in infrastructure the agent can't edit, like auth and rate limiting in a service mesh: a proxy between agent and model sees every call regardless of what the agent remembers.
- Filter contract: each filter is an HTTP service; 200 passes (optionally with a mutated body), 4xx blocks so the model never sees the request, 5xx signals an internal failure. Filters run in order and the first block wins.
- Filter both directions. Input filters catch prompt injection and redact PII (emails, SSNs replaced with placeholders like `[EMAIL_0]`); output filters catch dangerous actions in a clean prompt's answer (`rm -rf`, `drop table`, bulk delete) and restore redacted values, chunk by chunk for streaming.
- Anything every agent needs (guards, PII handling, query rewriting, tracing) belongs in this shared layer: written once, audited in one place, changed without touching agent code. Keyword lists are only a demo; swap in a classifier or moderation API behind the same interface.

## Links

- [Plano](https://github.com/katanemo/plano) — Open-source AI-native proxy and data plane for agent apps (Envoy-based) that handles filter chains, model routing and OpenTelemetry tracing outside agent code; summary from the issue. (not read: fetch limit)

## Packages and tools

- [Plano](https://github.com/katanemo/plano) — AI proxy with input/output filter chains, model routing and tracing; started with `planoai up <config>` · area: ai-llm
- [OpenClaw](https://github.com/openclaw/openclaw) — Open-source personal agent with a Gateway daemon; can point at any OpenAI-compatible endpoint such as a local proxy · area: ai-llm
- [FastAPI](https://github.com/fastapi/fastapi) — Python web framework used to write the filter services · area: web-frameworks
- [Uvicorn](https://github.com/encode/uvicorn) — ASGI server used to run the filters · area: web-frameworks
- [Envoy](https://github.com/envoyproxy/envoy) — The proxy Plano downloads and builds on · area: http-networking
- [OpenTelemetry](https://opentelemetry.io/) — Tracing standard Plano uses to show which filter passed or blocked a request · area: observability

## Worth learning next

- Build the same pattern in Node.js: a small gateway in front of an LLM API with pluggable pre- and post-request middleware (compare LiteLLM, Envoy AI Gateway or a custom Fastify proxy).
- Learn how context compaction works in coding and personal agents, and which instructions should move into hooks, permissions or external policy instead.
- Study reversible PII tokenisation (placeholder maps per request) and its edge cases with streaming responses.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/a-disaster-free-way-to-run-openclaw
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19d269cabde84378)
