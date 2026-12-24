---
title: "Why Ramp built its own in-house coding agent, Inspect"
source: "The Pragmatic Engineer"
date: 2026-08-25
topic: llm-usage
tags: [background-agents, coding-agents, agent-sandboxes, agent-platform, developer-productivity, opencode]
link: "https://newsletter.pragmaticengineer.com/p/why-ramp-built-inspect"
gmail_thread: "1a03987aae423037"
---

## Summary

Deep dive into Inspect, the internal background coding agent at fintech Ramp, based on interviews with its CTO, head of engineering and founding engineer. Inspect runs OpenCode inside remote sandboxes that are full developer machines (Postgres, Redis, RabbitMQ, Temporal, Chromium, VS Code Server), wired to Ramp's internal data, telemetry and feature flags, so it can verify its own backend and frontend changes. About 75% of merged PRs at Ramp now come from Inspect sessions, and more than 200 internal agents (code review, on-call, QA, data analyst) are built on it. The free part explains why Ramp built rather than bought, how it is used, and the stack (React/Vite, Cloudflare Durable Objects and Agents SDK, SQLite, Modal sandboxes); the architecture details are for paid subscribers.

## Key takeaways

- The edge of an in-house agent is context, not the model: give it the same tools, data and access an engineer has (telemetry, feature flags, read-only prod replica, Snowflake, Slack), and "model intelligence" becomes the only limit.
- Close the loop on the remote machine: run tests, read telemetry and check feature flags for backend changes, and return screenshots and live previews for frontend changes.
- Remote sandboxes remove the local limit of one or two concurrent agent sessions and centralise environment setup; Ramp provisions a full dev environment in under 5 seconds.
- Adoption followed the pivot to background agents: about 60% of merged PRs two months after the November 2025 v2 launch, 75% by May, and over one million sessions by July 2026, with a team of 5.5 people and 150+ contributors.
- Use the agent as a platform: Slack "@inspect fix this" opens a PR from thread context; ReviewBuddy (team-tuned code review) was built by one engineer in a week; an on-call assistant gathers incident context; Testo writes Playwright tests; error alerts from Sentry or Datadog become draft PRs.
- Pick an open, model-agnostic harness with an API: OpenCode's HTTP API made it easy to embed; all Inspect sessions are public inside the company, with no opt-out, to encourage collaboration.
- The v1 (a Chrome extension for designers to make small UI edits) flopped because engineers could already edit a line and non-developers still needed a local setup; removing local setup is what unlocked use.

## Links

- [Inspect](https://inspect.ramp.engineering/) — Ramp's internal page for the tool, described as "your personal Ramp engineer"; there is little public content beyond the title.
- [Codename goose (Block)](https://block.xyz/inside/block-open-source-introduces-codename-goose) — Block's open-source, Apache 2.0 agent framework that connects LLMs to real actions through MCP, with desktop and CLI interfaces.
- [Minions (Stripe)](https://stripe.dev/blog/minions-stripes-one-shot-end-to-end-coding-agents) — Stripe's in-house agents write the code for over a thousand merged PRs a week; each run starts from Slack in a pre-warmed devbox ready in about 10 seconds and uses 400+ internal MCP tools.
- [Under the River (Shopify)](https://shopify.engineering/under-the-river) — Shopify's Slack-native agent River co-authors about one in eight merged PRs; in 30 days it ran 59,918 sessions in 5,170 channels, on a durable session platform called Aquifer.
- [How Claude Code is built](https://newsletter.pragmaticengineer.com/p/how-claude-code-is-built) — Earlier deep dive: Claude Code grew from a terminal prototype, is written in TypeScript with React, Ink, Yoga and Bun, and writes about 90% of its own code.
- [Building OpenCode with Dax Raad](https://newsletter.pragmaticengineer.com/p/opencode) — Podcast with OpenCode's co-founder on growing from about 650,000 to nearly 8 million monthly users, why AI doesn't automatically speed teams up, and tech-debt risks of generated code.
- [Meet Ramp Research](https://builders.ramp.com/post/meet-ramp-research) — Ramp's post on its agentic data analyst, which answers more than 1,000 data questions a month from Slack.

## Packages and tools

- [OpenCode](https://github.com/sst/opencode) — Open-source, model-agnostic coding agent with an HTTP API; the harness inside Inspect. · area: ai-llm
- [goose](https://github.com/block/goose) — Block's open-source on-machine AI agent built on MCP. · area: ai-llm
- [Cloudflare Agents SDK](https://github.com/cloudflare/agents) — SDK for stateful agents on Durable Objects, used in Inspect's backend. · area: ai-llm
- [Modal](https://modal.com) — Serverless compute platform providing Inspect's fast-starting sandboxes. · area: devops-infra
- [Temporal](https://temporal.io) — Durable workflow engine available inside the sandbox. · area: messaging-queues
- [RabbitMQ](https://www.rabbitmq.com) — Message broker run in the sandbox for development. · area: messaging-queues
- [Playwright](https://playwright.dev/) — Browser automation and testing; the Testo agent writes Playwright tests. · area: testing
- [Snowflake](https://www.snowflake.com/en/) — Data warehouse that the debug and research agents query. · area: databases-orms
- [dbt](https://www.getdbt.com/) — SQL transformation framework whose tables Ramp Research reads. · area: databases-orms
- [Looker](https://cloud.google.com/looker) — BI tool connected to Ramp Research. · area: observability
- [Vite](https://www.npmjs.com/package/vite) — Frontend build tool used for Inspect's React UI. · area: build-tooling

## Worth learning next

- Build a minimal background agent: OpenCode or Claude Code headless inside a Docker sandbox with your service's dependencies, triggered from Slack.
- Give agents safe production context: read-only replicas, sanitised data, scoped API tokens and audit logs.
- Cloudflare Durable Objects as per-session state for long-running agents.

## Source

- Issue on the web: https://newsletter.pragmaticengineer.com/p/why-ramp-built-inspect
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a03987aae423037)
