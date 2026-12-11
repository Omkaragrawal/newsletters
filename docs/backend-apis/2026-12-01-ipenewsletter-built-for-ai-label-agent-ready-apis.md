---
title: "How Your \"Built for AI\" Label Is Actually Screwing You Over."
source: "Last Week in Plain English"
date: 2026-12-01
topic: backend-apis
tags: [api-design, developer-experience, coding-agents, telemetry, rate-limits]
link: "https://ipenewsletter.substack.com/p/why-built-for-ai-positioning-hurts-devtools"
---

## Summary

Argues that vague "built for AI agents" positioning leads coding agents to wire up the wrong products and invent API fields, because LLMs fill gaps with defaults from better-known competitors. Drawing on the authors' own transactional email API, it recommends docs that state exactly what a product does and refuses to do, publish daily throttles, show runtime-specific config side by side and list unsupported fields, plus a checklist for CLI/SDK telemetry that agents commonly get wrong.

## Key takeaways

- Distinguish agent-native infrastructure (an agent's own mailbox or identity) from ordinary app plumbing (a send-only email API); LLMs treat adjacent categories as interchangeable unless docs draw the line.
- MCP servers belong in the developer's IDE for setup tasks; production traffic should go through plain committed API calls, not through MCP.
- Daily caps matter more than monthly free quotas: a 100/day limit breaks launch-day signups despite thousands of unused monthly sends, so publish exact throttles and log retention in tables.
- Portable handlers are not portable config: Hono on Bun reads `process.env`, while on Cloudflare Workers secrets come from the typed `c.env` binding (and `process.env` is empty without the compatibility flag); document both patterns.
- Explicitly list unsupported request fields (for example `replyTo`), otherwise agents add them from training data.
- CLI telemetry hygiene: never send raw git remotes (they can embed tokens), file paths, `process.env` or user info; hash project IDs locally, respect `DO_NOT_TRACK`, `CI` and non-interactive terminals, ask consent before the first send, and review the exact payload before shipping.

## Worth learning next

- Writing LLM-friendly API docs (llms.txt, explicit schemas and error contracts) for Node.js services that coding agents will integrate against.
- Building privacy-safe, opt-in telemetry into a Node.js CLI with an allowlisted payload schema.
