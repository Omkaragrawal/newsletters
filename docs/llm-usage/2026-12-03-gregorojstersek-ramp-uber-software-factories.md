---
title: "How Ramp and Uber Build Software Factories"
source: "Engineering Leadership (Gregor Ojstersek)"
date: 2026-12-03
topic: llm-usage
tags: [coding-agents, software-factory, developer-productivity, engineering-leadership]
link: "https://newsletter.eng-leadership.com/p/how-ramp-and-uber-build-software"
---

## Summary

Second part of a series on "software factories", companies automating the software development lifecycle with AI agents. The free portion covers Ramp's in-house coding agent Inspect: cloud sandboxes with the full dev stack, wiring into observability and feature-flag tools so the agent can verify its own work, and adoption without mandates. The Uber section (requirements assistant, implementation and verification agents) is paywalled in the email.

## Key takeaways

- The differentiator is "closing the loop": the agent has the context and tools to prove a change works (run tests, read telemetry, query feature flags for backend; screenshots and live previews for frontend).
- Each session runs in a sandboxed cloud VM with everything an engineer has locally (Postgres, Temporal, Vite) and integrations with Sentry, Datadog, LaunchDarkly, GitHub, Slack and CI.
- Cloud-hosted, multiplayer sessions mean work continues without a laptop open and others can take over; agents are invoked from Slack, GitHub and the issue tracker.
- Workflow shift: start by asking the agent to fix or build something, then review the PR, rather than opening the IDE first.
- No mandate to use it; adoption came from it having better repo-specific context. Ramp reported 74% of merged PRs authored by the agent, with a human still approving and merging.
- Sponsor angle worth noting: set token budgets by productive output per dollar rather than blanket caps.

## Worth learning next

- Giving coding agents verification tools (test runners, log/trace queries) via MCP for your own services.
- Ephemeral sandboxed dev environments (containers or microVMs) for agent sessions.
