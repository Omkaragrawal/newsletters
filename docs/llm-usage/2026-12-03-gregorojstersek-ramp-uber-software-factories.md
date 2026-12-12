---
title: "How Ramp and Uber Build Software Factories"
source: "Engineering Leadership (Gregor Ojstersek)"
date: 2026-12-03
topic: llm-usage
tags: [coding-agents, software-factory, developer-productivity, engineering-leadership]
link: "https://newsletter.eng-leadership.com/p/how-ramp-and-uber-build-software"
gmail_thread: "1a23cd8c2c7ba4a9"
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

## Links

- [How Ramp and Uber Build Software Factories](https://newsletter.eng-leadership.com/p/how-ramp-and-uber-build-software) — The post itself; apart from tool homepages and the first part of the series, its free part has no outbound content links, and it describes Ramp's Inspect agent closing the loop with tests, telemetry and feature flags in cloud sandboxes.

## Packages and tools

- [Modal](https://modal.com/) — Serverless cloud for running code in containers and sandboxes; each Inspect session runs in a sandboxed VM on it · area: devops-infra
- [Vite](https://www.npmjs.com/package/vite) — Frontend dev server and build tool, part of the local stack inside each agent sandbox · area: build-tooling
- [PostgreSQL](https://www.postgresql.org/) — Relational database available inside each agent sandbox · area: databases-orms
- [Temporal](https://temporal.io/) — Durable workflow execution engine, also available in the sandbox · area: messaging-queues
- [Sentry](https://sentry.io/) — Error and performance monitoring that Inspect can read to verify changes · area: observability
- [Datadog](https://www.datadoghq.com/) — Monitoring and telemetry platform Inspect queries when checking backend work · area: observability
- [LaunchDarkly](https://launchdarkly.com/) — Feature flag platform Inspect can query · area: devops-infra
- [Braintrust](https://www.braintrust.dev/) — LLM evaluation and observability platform wired into Inspect · area: ai-llm
- [GitHub](https://github.com/) — Code hosting where Inspect opens PRs and can be invoked · area: devops-infra
- [Buildkite](https://buildkite.com/) — CI/CD platform integrated with Inspect · area: devops-infra
- [Slack](https://slack.com/) — Team chat where engineers can ask Inspect to fix something from a screenshot · area: utilities
- [Linear](https://linear.app/) — Issue tracker from which Inspect can also be invoked · area: utilities

## Worth learning next

- Giving coding agents verification tools (test runners, log/trace queries) via MCP for your own services.
- Ephemeral sandboxed dev environments (containers or microVMs) for agent sessions.

## Source

- Issue on the web: https://newsletter.eng-leadership.com/p/how-ramp-and-uber-build-software
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a23cd8c2c7ba4a9)
