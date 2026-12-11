---
title: "Why AI-Written Code Still Fails at Specs, Hooks, and UX."
source: "Last Week in Plain English"
date: 2026-11-17
topic: llm-usage
tags: [coding-agents, mcp, openapi, ci, contract-testing]
link: "https://ipenewsletter.substack.com/p/why-ai-written-code-still-fails-at-specs-hooks-and-ux"
---

## Summary

A builder's log on running background coding agents and designing agent-friendly tools. The main lessons: agents optimise locally for their prompt, so repo-wide consistency has to be enforced by CI invariants; integrations are easiest where libraries expose "bring your own provider" hooks; and MCP servers need careful scoping so they don't flood agent context. It also includes notes on getting a product cited by AI search engines and a short news roundup.

## Key takeaways

- Background agents introduce cross-file drift (e.g. static OpenAPI JSON and YAML diverging) and ignore failing tests outside their task; generate one spec format from the other and fail CI on drift.
- Write contract tests that fail the build when a new route or doc page isn't wired into menus, indexes or `llms.txt`.
- Library callback hooks (e.g. Better Auth's `sendVerificationEmail`) are good integration points; follow the host's security guidance, such as not awaiting email sends in password reset to avoid account-existence timing leaks.
- Keep MCP servers small: every tool definition is injected into context on every turn, so a 40-tool server burns tokens and causes wrong tool choices.
- Cap MCP list/search responses (10-20 items, summaries) and fetch details by ID; Claude Code rejects MCP output over ~25k tokens by default.
- Offer both a local `npx` stdio server and a hosted HTTP endpoint, and add allowlists for outbound side effects.

## Worth learning next

- Build a small, well-scoped MCP server in Node.js for an internal API.
- CI checks that keep OpenAPI specs, routes and docs in sync.
