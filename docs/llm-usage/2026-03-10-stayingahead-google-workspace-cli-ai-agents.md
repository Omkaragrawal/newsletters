---
title: "[GUIDE] google workspace x ai agents"
source: "Staying Ahead"
date: 2026-03-10
topic: llm-usage
tags: [mcp, cli-tools, ai-agents, google-workspace, automation]
link: "https://www.stayingahead.com/p/guide-google-workspace-x-ai-agents"
gmail_thread: "19cd7aa27875822f"
---

## Summary

A setup guide for `gws`, an open-source command-line tool from the googleworkspace GitHub org that exposes Gmail, Drive, Calendar, Sheets, Docs, Chat and the rest of Workspace to people and AI agents. It builds its commands at runtime from Google's Discovery Service, returns structured JSON and ships a built-in MCP server, so an agent such as OpenClaw can call Workspace APIs without Zapier-style glue. The guide walks through install, OAuth setup, wiring it into an MCP client, four prompt-driven automations (daily inbox brief, meeting prep pack, weekly client-email tracker, Drive cleanup audit) and direct CLI use. It also lists three small AI-coding dev tools.

## Key takeaways

- Generating commands from the Discovery Service means new Workspace endpoints appear without a CLI update; the same idea (build the tool surface from an API description) is how you can turn any OpenAPI-described service into agent tools.
- Mind MCP tool limits: each Workspace service adds roughly 10 to 80 tools while many MCP clients cap at 50 to 100 tools in total, so enable only the services an agent actually needs.
- New Google OAuth apps start in "testing" mode; unless your own account is added as a test user you get an unexplained "Access blocked" error. Expect 15 to 20 minutes of Cloud project and consent-screen setup the first time.
- Use `--dry-run` to print the exact HTTP request before any write, and `--page-all` to paginate automatically and stream results as NDJSON for large Drive or Gmail queries.
- Credentials are stored AES-256 encrypted and tied to the OS keyring, with multiple accounts selectable via `--account`.
- Caveats: it is pre-1.0 (pin the version) and built with Google DevRel involvement but not an officially supported Google product.

## Links

- [googleworkspace/cli on GitHub](https://github.com/googleworkspace/cli) — The project repo for `gws`, the Discovery-driven Workspace CLI with a built-in MCP server; summary from the issue. (not read: fetch limit)

## Packages and tools

- [@googleworkspace/cli](https://www.npmjs.com/package/@googleworkspace/cli) — `gws`, a CLI and MCP server for every Google Workspace API, generated at runtime from Google's Discovery Service; installs a native binary. · area: cli-terminal
- [OpenClaw](https://github.com/openclaw/openclaw) — Self-hosted personal AI agent that can use MCP servers; used here as the client for `gws`. · area: ai-llm
- [BetterBugs MCP](https://www.betterbugs.io/mcp) — MCP server that gives coding agents full bug context (console and network logs, recordings, environment). · area: ai-llm
- [Axel](https://axel.build/) — Native macOS task manager that queues tasks to Claude Code, Codex or OpenCode in parallel git worktrees with an approval inbox. · area: ai-llm
- [Snap](https://snap-dock.co/) — macOS dock for AI coding workflows: numbered UI screenshots, a prompt optimizer and agent session cost tracking. · area: ai-llm

## Worth learning next

- Generating MCP tools from an OpenAPI spec for your own Node.js services, and keeping the exposed tool set small.
- OAuth consent-screen modes, scopes and token storage for agents that act on a user's account.

## Source

- Issue on the web: https://www.stayingahead.com/p/guide-google-workspace-x-ai-agents
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19cd7aa27875822f)
