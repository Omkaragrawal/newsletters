---
title: "Uber’s AI infra, from the inside"
source: "The Pragmatic Engineer"
date: 2026-10-14
topic: ai-engineering
tags: [llm-gateway, coding-agents, ai-spend, code-review, developer-productivity, case-study]
link: "https://newsletter.pragmaticengineer.com/p/ubers-ai-infra-from-the-inside"
gmail_thread: "1a13b6705767b33e"
---

## Summary

This podcast write-up with Uber Distinguished Engineer Uday Kiran Medisetty covers how Uber's internal developer tooling became the base for its AI agent setup. Uber built many systems in-house because nothing existed at its scale (service ownership tracking, the M3DB metrics store, the Cadence workflow engine, a combined feature flag and experimentation platform), and cities are a first-class concept down to infrastructure. Since 2023 every AI feature goes through a single model gateway that adds security checks, latency tracking, per-user spend tracking and audit logs, and a wrapper lets engineers switch between coding agent harnesses while keeping their settings. The episode also covers spend tiers, AI-assisted code review with risk scores, a CI overload caused by agent-generated PRs, and how Uber now tags PRs by type instead of measuring PR velocity.

## Key takeaways

- A single model gateway makes products vendor-agnostic and gives one place for guardrails, latency monitoring, spend tracking and audit logs.
- Uber uses spend tiers per engineer with manager sign-off for more, plus a tool that suggests ways to cut token use; token costs dropped about 50% in a few months.
- Humans still review every PR, but AI review, screenshots or videos and a risk score arrive first so reviewers know how much attention a change needs.
- CI jobs more than doubled in a year; cheap checks (lint, build rules) moved into a local validate step agents run before opening a PR.
- PR counts are a weak metric with agents; tagging PRs as feature, bugfix, maintenance, testing or docs shows where effort goes.
- Engineering work shifts towards building good context for agents, multitasking across parallel tasks, and verifying output.
- Years of investment in dev environments, service registries and tracing made the agent tooling fast to build: what helps engineers also helps agents.

## Links

- [Podcast episode on YouTube](https://www.youtube.com/watch?v=MDUYSMJmi8A) — Pragmatic Engineer episode page with Uber Distinguished Engineer Uday Kiran Medisetty on how Uber's developer tooling grew from pre-AI systems to agents wired into code, internal services and engineering knowledge, covering background agents, code review changes, token costs and how productivity is measured, with chapter timestamps.

### Takeaways
- [Chronosphere](https://chronosphere.io/) — Homepage of Chronosphere, an observability platform for Kubernetes and microservices with a telemetry pipeline for collecting and routing data; it notes the company is now part of Palo Alto Networks.
- [Temporal](https://temporal.io/) — Homepage of Temporal, the open-source durable execution platform whose workflows save state at each step so they can resume after failures, available self-hosted or as Temporal Cloud.

### References
- [Bazel](https://opensource.google/projects/bazel) — Google Open Source page for Bazel, the build system Google uses internally for fast, correct builds of client and server software, with extensible custom build rules and links to rule sets for Go, Rust and Apple platforms.
- [Instinct](https://instinct.com) — Product page for Instinct, a personal assistant you reach by text, phone, messaging apps or its mobile apps that books reservations, reschedules appointments, tracks flights and pays bills, asking for approval before purchases.
- [Muse](https://ai.meta.com/muse) — Meta's model family, listed among the products mentioned in the episode without further detail. (not read: failed)
- [Grok Bot](https://grok.com/product/bot) — Product page for Grok Bot, xAI's AI teammates that work inside Slack, Teams and video calls, each with its own cloud computer, teachable workflows and approval gates before sending, spending or deleting.

## Packages and tools

- [M3DB](https://github.com/m3db/m3) — Uber's open-sourced distributed metrics database, built because no vendor handled its load · area: observability
- [Cadence](https://github.com/cadence-workflow/cadence) — Uber's open-sourced durable workflow engine for long-running, multi-day flows · area: devops-infra
- [Temporal](https://temporal.io/) — Workflow platform derived from Cadence · area: devops-infra
- [Chronosphere](https://chronosphere.io/) — Observability platform built on M3DB · area: observability
- [Claude Code](https://www.npmjs.com/package/@anthropic-ai/claude-code) — Anthropic's terminal coding agent, one of the harnesses Uber's wrapper supports · area: ai-llm
- [Codex](https://github.com/openai/codex) — OpenAI's coding agent CLI, another supported harness · area: ai-llm
- [OpenCode](https://opencode.ai/) — Open-source terminal coding agent, also supported by Uber's harness wrapper · area: ai-llm
- [Jaeger](https://www.jaegertracing.io/) — Distributed tracing system whose data helped build Uber's routing and context graph for agents · area: observability
- [Bazel](https://bazel.build/) — Google's build system, discussed in the context of testing at scale · area: build-tooling
- [Apache Thrift](https://thrift.apache.org/) — RPC and IDL framework; Uber's existing Thrift registry sped up its MCP gateway · area: http-networking
- [Protocol Buffers](https://protobuf.dev/) — Schema and serialisation format whose registry was also reused for the MCP gateway · area: http-networking

## Worth learning next

- Put an LLM gateway (for example LiteLLM or a small Node.js proxy) in front of model calls in your services to centralise keys, retries, logging and cost per team.
- Look at Temporal (the successor to Cadence) for durable multi-step workflows that would otherwise need hand-built Kafka consumers and retry state.

## Source

- Issue on the web: https://newsletter.pragmaticengineer.com/p/ubers-ai-infra-from-the-inside
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a13b6705767b33e)
