---
title: "How to Design a Good MCP Server"
source: "Refactoring"
date: 2026-10-15
topic: ai-engineering
tags: [mcp, tool-design, api-design, idempotency, error-handling]
link: "https://refactoring.fm/p/how-to-design-a-good-mcp-server"
gmail_thread: "1a13e9cadae259c2"
---

## Summary

Luca Rossi argues that many MCP servers are weak because teams treat them as thin API wrappers, and lays out how to design them for an agent caller. Start from the handful of jobs users ask agents to do and design one tool or a short chain per job, rather than mapping every REST endpoint to a tool; Notion and Block both found the one-to-one mapping worked poorly. Treat tool names and descriptions as runtime instructions, expect the agent to improvise and retry, and make errors explain how to recover. Running an MCP server in production also means testing across several hosts, keeping up with fast protocol changes, and handling separate directory submissions, which affects whether to self-host or use a managed platform.

## Key takeaways

- Design tools around jobs ("file this bug with a repro and assignee"), aiming for tools that finish a job in one or two calls.
- Too fine-grained tools cost many LLM round trips; one giant tool gives brittle arguments and messy auth.
- Descriptions are read every turn: name tools the way users phrase requests, and state constraints, preconditions and when not to use the tool (Sentry's "NOT for logs, use search_logs" is the example).
- Expect improvised arguments and retries: use strict schemas, safe defaults, idempotency keys on writes and MCP tool annotations such as destructive or read-only hints.
- Errors should say what went wrong, why, and what to try next; log the most common agent errors to find confusing tool surfaces.
- Test golden prompts on several real hosts, because the same server can pass with one client and fail with another.
- The MCP spec has changed a lot (the 2026-07-28 revision removed sessions and the initialize handshake and changed auth), so assign an owner to keep servers current.

## Links

### Why MCP design matters now

- [Agents as distribution platforms](https://x.com/skirano/status/2105353473118404648) — Pietro Schirano, CEO of Magic Path, encourages developers to build plugin extensions for ChatGPT, pointing to growth of more than 2000% as a sign that agents are becoming a place where users find products.
- [Figma MCP backlash](https://x.com/badlogicgames/status/2105234146499203255) — Mario Zechner reacts to Figma's MCP server only allowing a hardcoded list of clients, and says MCP is in a mixed state: better than a year ago, but with some regressions.
- [MCP creator's reply on client allow-lists](https://x.com/GayaniFigma/status/2105295629941350454) — Per the newsletter, one of the protocol's creators replied that locking a server to a fixed set of clients goes against how MCP is meant to work. (not read: failed)
- [How to Design APIs for an AI World](https://refactoring.fm/p/how-to-design-apis-for-an-ai-world) — Luca's earlier piece with Postman co-founder Ankit Sobti on the shift from apps built for humans, to software, to AI callers, and what API design, AI-first protocols and agent-to-agent traffic mean for API teams.

### Jobs instead of endpoints

- [Notion's hosted MCP server: an inside look](https://www.notion.com/blog/notions-hosted-mcp-server-an-inside-look) — Notion explains how it moved from an open-source server that mapped API endpoints one-to-one to a hosted server with OAuth, tools shaped around agent tasks, and pages exchanged as Notion-flavored Markdown.
- [Notion MCP supported tools](https://developers.notion.com/guides/mcp/mcp-supported-tools) — Reference list of the hosted server's tools for search, pages, databases, comments, files, Skills, Custom Agents and calendar, with notes on rate limits.
- [Block's Playbook for Designing MCP Servers](https://engineering.block.xyz/blog/blocks-playbook-for-designing-mcp-servers) — Lessons from building more than 60 internal MCP servers: start from workflows, keep names and parameters clear, budget tokens, use OAuth and annotations, and gate tools by risk level, with Google Calendar and Linear as worked examples.

### Designing for an agent caller

- [Sentry search_errors tool](https://github.com/getsentry/sentry-mcp/blob/main/packages/mcp-core/src/tools/catalog/search-errors.ts) — Source of the Sentry MCP tool that searches error events (exceptions, crashes, stack traces, counts and time series), whose description sends agents to search_issues for grouped issues and search_logs for log lines.
- [Stripe idempotent requests](https://docs.stripe.com/api/idempotent_requests) — Stripe API reference on sending an Idempotency-Key header so a retried POST returns the original result instead of creating a duplicate.
- [MCP tool annotations](https://modelcontextprotocol.io/specification/draft/schema#toolannotations) — The MCP draft schema reference, including the ToolAnnotations type with hints such as read-only, destructive and idempotent that clients can use to decide when to ask for confirmation.
- [MCP Apps overview](https://modelcontextprotocol.io/extensions/apps/overview) — Describes the extension that lets a tool return an interactive HTML interface which hosts such as Claude, VS Code Copilot and Microsoft 365 Copilot render in a sandbox, for things like dashboards, forms and maps.
- [OpenAI MCP Extensions walkthrough](https://manufact.com/blog/openai-mcp-extensions) — Luigi Pederzani shows how ChatGPT's MCP Extensions add sidebar entry points, fullscreen views and shared context to an MCP server, with the registration pattern and MagicPath examples.

### The production lifecycle

- [Test your MCP server in Claude Code, Codex, and ChatGPT](https://manufact.com/blog/mcp-evals-coding-agents) — Pietro Zullo walks through running the same evals inside several hosts, recording tool calls, scoring with an LLM judge, and fixing the tool descriptions that cause failures.
- [The 2026-07-28 MCP Spec Release Candidate](https://blog.modelcontextprotocol.io/posts/2026-07-28-release-candidate/) — The maintainers' overview of the biggest spec revision so far: a stateless core, an Extensions framework (MCP Apps, Tasks), stricter OAuth and OpenID Connect rules, and deprecations such as roots and sampling under a new lifecycle policy.

## Packages and tools

- [mcp-use](https://www.npmjs.com/package/mcp-use) — Open-source TypeScript (and Python) framework from Manufact for building MCP servers, clients and MCP Apps; v2 adds React views, an inspector, tunneling and CLI tooling · area: ai-llm
- [Manufact](https://manufact.com) — Managed MCP cloud that deploys servers from a repo, runs cross-client tests, monitors usage and checks readiness for directory publishing · area: devops-infra
- [sentry-mcp](https://github.com/getsentry/sentry-mcp) — Sentry's MCP server, cited for tool descriptions that say when not to use a tool · area: observability
- [Notion MCP](https://developers.notion.com/guides/mcp/mcp-supported-tools) — Notion's hosted MCP server, rebuilt around page-level Markdown tools instead of block endpoints · area: ai-llm
- [Goose](https://github.com/block/goose) — Block's open-source AI agent, which uses tool annotations to decide when to ask the user for confirmation · area: ai-llm
- [OpenCode](https://opencode.ai) — Open-source coding agent, one of the clients shut out by Figma's client allow-list · area: ai-llm
- [Pi](https://github.com/badlogic/pi-mono) — Mario Zechner's coding agent, also blocked by the Figma allow-list · area: ai-llm
- [Codex](https://github.com/openai/codex) — OpenAI's coding agent, used as one of the test hosts in Manufact's cross-client eval example · area: ai-llm

## Worth learning next

- Build a small MCP server in TypeScript for one backend workflow, with idempotency keys and recovery-oriented error messages, and test it from two different clients.
- Read the latest MCP spec revision, focusing on stateless requests and the auth changes.

## Source

- Issue on the web: https://refactoring.fm/p/how-to-design-a-good-mcp-server
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a13e9cadae259c2)
