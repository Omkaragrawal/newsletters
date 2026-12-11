---
title: "The Only Way to Debug AI Agents at Scale"
source: "System Design One"
date: 2026-11-14
topic: ai-engineering
tags: [ai-agents, observability, opentelemetry, evals, finops, mcp]
link: "https://newsletter.systemdesign.one/p/ai-agent-observability-opentelemetry"
---

## Summary

A guest deep dive on running AI agents reliably in production. It lays out a reference architecture for agentic systems (reasoning and orchestration, agent discovery via A2A, tool access via MCP, memory, security and guardrails), then explains how to trace agent executions end to end with OpenTelemetry, evaluate agent quality from telemetry, and attribute cost per execution.

## Key takeaways

- An agent harness wraps the model with a reasoning loop, context/memory management, evals, security, guardrails and human-in-the-loop approval.
- Authorization must be enforced by tools and services, not by instructions to the model; a tool gateway checks permissions before acting.
- Separate memory by type: working context, durable execution state/checkpoints, and long-term memory (vector store only for semantic recall).
- OpenTelemetry model: one task = one trace; each model call, tool call and agent step is a span; retries are separate spans; use span links for async or cross-trace work; propagate W3C Trace Context; keep ids opaque and put meaning in attributes (gen_ai.* semantic conventions).
- Watch at runtime for goal drift, recursive loops, unexpected tool calls and cost overruns; a trace can show, for example, 20 of 30 seconds spent waiting on an external API.
- Evaluate task success, groundedness and tool-use efficiency (a 100% tool-call success rate can still hide five unnecessary searches); validate LLM-as-judge scores against human-reviewed examples.
- Avoid logging sensitive prompts, credentials or personal data in telemetry, and treat telemetry retention and integrity as part of auditability.

## Worth learning next

- Instrumenting a Node.js agent service with the OpenTelemetry SDK and GenAI semantic conventions.
- Building an offline eval pipeline from stored traces for regression testing prompt/model changes.
- Per-task cost attribution (tokens, tool calls, infra) for LLM features on AWS.
