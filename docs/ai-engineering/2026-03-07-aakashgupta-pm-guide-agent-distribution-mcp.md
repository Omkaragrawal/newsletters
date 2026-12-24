---
title: "The PM's Guide to Agent Distribution: MCP Servers, CLIs, and AGENTS.md"
source: "Product Growth (Aakash Gupta)"
date: 2026-03-07
topic: ai-engineering
tags: [mcp, agents-md, agent-skills, api-design, cli, idempotency]
link: "https://www.news.aakashg.com/p/master-ai-agent-distribution-channel"
gmail_thread: "19cc5c5731502a75"
---

## Summary

The post argues that AI agents are becoming a fifth software distribution channel, after retail, web, mobile and AI answer engines: agents find products through CLIs, MCP servers and machine-readable docs, then connect, authenticate and execute without any onboarding. The free half sets out an "agent-accessible product stack" on top of a solid API: documentation for machines (AGENTS.md, an OpenAPI spec, agent skills), a CLI, and an MCP server. It closes with what separates a good MCP server from a bad one; the paid half (audit, pitch, PRD, Claude Code sprint, teardowns of 10 MCP servers, common mistakes) is not in the mail.

## Key takeaways

- Fewer, outcome-shaped tools beat one tool per endpoint: agents start picking wrong tools past about 30 overlapping tools, and cutting Playwright's MCP server from 26 tools to 8 raised accuracy. A single `track_order(email)` that calls three APIs internally is better than three tools the agent has to chain.
- Everything sits on the API: MCP servers and CLIs are wrappers over it, so broken auth or a messy API can't be fixed one layer up.
- Agents retry on timeouts, so make endpoints idempotent and handle duplicates; return 429 with `Retry-After` so agents back off instead of hammering.
- Auth must work without a browser in the critical path: OAuth 2.0 device flow for users, API keys for server-to-server.
- Errors should be actionable for a machine ("API_TOKEN is invalid, reconfigure the MCP server"), not "Access denied".
- Effective AGENTS.md files (per GitHub's study of 2,500+) put runnable commands first, show code over prose, state what agents must never do and pin exact framework versions.
- An OpenAPI spec is the machine-readable contract that tools can convert into an MCP server automatically; without a spec, no conversion.
- Unix-style CLIs (composable commands, JSON output, env-var auth, exit codes) were agent-friendly before agents existed; companies with good CLIs got agent access for free.

## Links

The mail's links are tracking redirects; the pages below are the sources it cites, found by search. Links to the author's older posts (activation, onboarding, PLG, growth loops, AEO/GEO) are not listed.

- [Model Context Protocol](https://modelcontextprotocol.io/) — The open protocol for exposing tools and data to AI clients that the post treats as the main agent distribution surface. (not read: fetch limit)
- [Linux Foundation announces the formation of the Agentic AI Foundation](https://www.linuxfoundation.org/press/linux-foundation-announces-the-formation-of-the-agentic-ai-foundation) — December 2025 launch of the foundation that took over MCP (from Anthropic) and AGENTS.md (from OpenAI), with OpenAI and Block as co-founders and big cloud vendors as members. (not read: fetch limit)
- [Gartner: 40% of enterprise apps will feature task-specific AI agents by 2026](https://www.gartner.com/en/newsroom/press-releases/2025-08-26-gartner-predicts-40-percent-of-enterprise-apps-will-feature-task-specific-ai-agents-by-2026-up-from-less-than-5-percent-in-2025) — Gartner's forecast that embedded task-specific agents go from under 5% of enterprise apps in 2025 to 40% by the end of 2026. (not read: fetch limit)
- [AGENTS.md](https://agents.md/) — Home of the open format for instructions written for coding agents, a README for machines, used by tens of thousands of projects. (not read: fetch limit)
- [How to write a great agents.md: lessons from over 2,500 repositories (GitHub Blog)](https://github.blog/ai-and-ml/github-copilot/how-to-write-a-great-agents-md-lessons-from-over-2500-repositories/) — GitHub's analysis of what makes AGENTS.md files work: commands early, code examples, clear boundaries and exact versions. (not read: fetch limit)
- [Why less is more: the Playwright tool proliferation problem with MCP (Speakeasy)](https://www.speakeasy.com/blog/playwright-tool-proliferation) — Speakeasy's case that too many overlapping MCP tools confuse agents, shown by trimming Playwright's server from 26 tools to 8. (not read: fetch limit)

## Packages and tools

- [Model Context Protocol SDK](https://www.npmjs.com/package/@modelcontextprotocol/sdk) — Official TypeScript SDK for building MCP servers and clients; MCP SDKs reached about 97 million monthly downloads in their first year. · area: ai-llm
- [Speakeasy](https://www.speakeasy.com/) — Generates SDKs and MCP servers from an OpenAPI spec. · area: build-tooling
- [Gravitee](https://www.gravitee.io/) — API management platform that can expose an OpenAPI-described API as an MCP server. · area: http-networking
- [Stripe CLI](https://github.com/stripe/stripe-cli) — Stripe's command-line tool with JSON output that pipes into jq; cited as a CLI that became agent-accessible for free. · area: cli-terminal
- [GitHub CLI (gh)](https://cli.github.com/) — GitHub's CLI, one of the developer CLIs agents now use natively. · area: cli-terminal
- [Vercel CLI](https://vercel.com/docs/cli) — Vercel's deployment CLI, cited alongside AWS CLI, Terraform and Docker. · area: cli-terminal
- [jq](https://jqlang.org/) — Command-line JSON processor used to chain CLI output. · area: cli-terminal

## Worth learning next

- Build an MCP server in Node.js over an existing API with a handful of outcome-shaped tools, then test tool selection with an agent.
- Idempotency keys and `Retry-After` handling for APIs that agents will call and retry.
- OAuth 2.0 device authorization flow for CLI and agent sign-in.

## Source

- Issue on the web: https://www.news.aakashg.com/p/master-ai-agent-distribution-channel
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19cc5c5731502a75)
