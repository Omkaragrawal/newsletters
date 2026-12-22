---
title: "My agents are moving to the cloud"
source: "Refactoring"
date: 2026-09-08
topic: llm-usage
tags: [coding-agents, agent-design, cloud-agents, ai-workflow, developer-productivity]
link: "https://refactoring.fm/p/my-agents-are-moving-to-the-cloud"
gmail_thread: "1a07fd9bd11b1761"
---

## Summary

Luca Rossi's monthly update on his AI workflow for building Tolaria. He argues that most agent work will move from local machines (a Mac Mini, a half-open laptop) to cloud VMs, the same "cattle, not pets" arc applications followed, and describes splitting one do-everything orchestrator agent into five focused cloud-hosted agents for chief-of-staff work, product management, editing, sponsorships and growth metrics. It also covers Tolaria's React Native tablet prototype and a possible hosted version.

## Key takeaways

- Cloud-hosted agents are replicable, disposable, easy to run concurrently and reachable from a phone; local agents stay useful on the machine you actually use, but fleets belong in the cloud.
- A team of small, scoped agents beats one mega agent: his single "chief of staff" agent had drifted into doing everything, so he split product triage, editorial research and feedback, sponsorship ops and growth reporting into separate agents.
- Give each agent its data sources and a reporting duty: the product agent reads analytics, error tracking, GitHub issues, a feedback board and email, then dedupes, specs and puts items on the coding board, plus a daily decision brief.
- Use agents at the start and end of human work (research before writing, structured critique after a draft) while keeping the core writing human.
- A proxy for good delegation: ask "how can I use my computer less?" and "what can I do from my phone with voice notes?"
- His coding guardrails stay the same: a code-health MCP enforcing a target score, an automated PR reviewer for quality and security, a context engine, and fast remote CI so validation doesn't bottleneck agents.

## Links

- [My agents are moving to the cloud](https://refactoring.fm/p/my-agents-are-moving-to-the-cloud) — The essay itself; links to earlier episodes in the series (product management, AI coding, tools, summer updates), the cattle-vs-pets reference and the sponsors' tools are tracking redirects only (not read: from issue text).

## Packages and tools

- [React Native](https://reactnative.dev) — Framework used to rebuild Tolaria's UI as a universal tablet app · area: frontend-ui
- [OpenClaw](https://github.com/openclaw/openclaw) — Self-hosted agent orchestrator he used before moving to a hosted agent platform · area: ai-llm
- [Codex](https://github.com/openai/codex) — OpenAI's coding agent, still run for the coding work · area: ai-llm
- [PostHog](https://posthog.com) — Product analytics feeding the product-management agent · area: observability
- [Sentry](https://sentry.io) — Error tracking feeding the product-management agent · area: observability
- [Tailscale](https://tailscale.com) — Mesh VPN from his old self-hosted agent setup · area: devops-infra

## Worth learning next

- Running agents in disposable cloud VMs or containers with scoped credentials.
- Designing daily briefs and reporting formats so agent output is easy to review.

## Source

- Issue on the web: https://refactoring.fm/p/my-agents-are-moving-to-the-cloud
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a07fd9bd11b1761)
