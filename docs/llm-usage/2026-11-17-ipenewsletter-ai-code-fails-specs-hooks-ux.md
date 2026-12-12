---
title: "Why AI-Written Code Still Fails at Specs, Hooks, and UX."
source: "Last Week in Plain English"
date: 2026-11-17
topic: llm-usage
tags: [coding-agents, mcp, openapi, ci, contract-testing]
link: "https://ipenewsletter.substack.com/p/why-ai-written-code-still-fails-at-specs-hooks-and-ux"
gmail_thread: "1a1e8d859848ffb7"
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

## Links

### From the workshop

- [Better Auth](https://www.better-auth.com/) — Home of the TypeScript auth framework that handles sessions, schemas and plugins but leaves email delivery to you through async hooks for verification, password reset, magic links and OTPs. (not read: failed)

### The agent-ready checklist

- [Connect Claude Code to tools via MCP](https://code.claude.com/docs/en/mcp) — Claude Code's MCP docs, cited for the 25,000-token ceiling on a tool's output (MAX_MCP_OUTPUT_TOKENS). (not read: failed)

### The discoverability playbook

- [Lettr](https://lettr.com) — A site whose transactional email listicle Grok cited in earlier runs; the issue linked a specific comparison page here. (not read: failed)
- [Mailtrap](https://mailtrap.io) — Email testing and sending vendor whose comparison article Grok cited instead of the authors' pages. (not read: failed)
- [DevToolPicks](https://devtoolpicks.com) — A developer tool roundup site whose email listicle appeared in Grok's sources. (not read: failed)

### Bits and bytes

- [Apps built on Lovable AI expose passport details and 200,000 chat messages](https://cybernews.com/security/lovable-ai-apps-expose-personal-information/) — Cybernews on researchers who scanned 159,041 Lovable projects and found personal data readable without a login on many of the sites they checked closely. (not read: failed)
- [Introducing Gemini 4 Hydrogen](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-hydrogen/) — Google's announcement of the model now set as the default in AI Mode, which it says handles multi-part questions better and runs more background searches per question. (not read: failed)
- [Report claims Jensen Huang financed AI startups to absorb excess silicon](https://wccftech.com/jensen-huang-financed-ai-startups-absorb-excess-silicon/) — Coverage of an allegation that Nvidia funded startups and small clouds to keep buying its GPUs while TSMC output went unsold. (not read: failed)
- [eMudhra revokes 8 more CA certificates after private key mishap](https://bleepingcomputer.com/news/security/emudhra-revokes-8-more-ca-certificates-after-private-key-mishap) — BleepingComputer on eMudhra's incident report, which blames a one-off Python script for cutting eight private keys to a single byte while moving them between HSMs, unnoticed for about 18 months. (not read: failed)

## Packages and tools

- [Better Auth](https://www.npmjs.com/package/better-auth) — TypeScript auth framework with "bring your own transport" email hooks; it warns that awaiting email sends during password reset leaks whether an account exists · area: security
- [@ni-c/smtp-mcp](https://www.npmjs.com/package/@ni-c/smtp-mcp) — Community SMTP MCP server that can restrict outbound sends to an allowlist · area: ai-llm
- [email-smtp-imap-mcp](https://www.npmjs.com/package/email-smtp-imap-mcp) — MCP server for reading and replying in a personal IMAP inbox, given as a two-way contrast to outbound-only servers · area: ai-llm
- [OpenAPI](https://www.openapis.org) — API description format; the authors' JSON and YAML copies drifted until one is generated from the other · area: build-tooling
- [Claude Code](https://code.claude.com) — Anthropic's coding agent; rejects MCP tool responses over 25,000 tokens · area: ai-llm
- [Claude Desktop](https://claude.ai/download) — Anthropic's desktop app, cited as capping MCP output at around 150,000 characters · area: ai-llm
- [Cursor](https://cursor.com) — AI code editor that runs local MCP servers via npx · area: ai-llm
- [Lovable](https://lovable.dev) — AI app builder whose generated apps were found exposing user data · area: ai-llm
- [Postmark](https://www.npmjs.com/package/postmark) — Transactional email API that GPT still recommended by default · area: http-networking
- [Resend](https://www.npmjs.com/package/resend) — Transactional email API in the models' comparisons · area: http-networking

## Worth learning next

- Build a small, well-scoped MCP server in Node.js for an internal API.
- CI checks that keep OpenAPI specs, routes and docs in sync.

## Source

- Issue on the web: https://ipenewsletter.substack.com/p/why-ai-written-code-still-fails-at-specs-hooks-and-ux
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a1e8d859848ffb7)
