---
title: "How Spotify Used Portal to Reduce Claude Code Tokens by 90%"
source: "ByteByteGo"
date: 2026-12-09
topic: llm-usage
tags: [claude-code, token-optimization, model-routing, hooks, coding-agents]
link: "https://blog.bytebytego.com/p/how-spotify-used-portal-to-reduce"
gmail_thread: "1a25ba79d95ca1f8"
---

## Summary

Spotify kept Claude as the main coding agent but delegated bulk reading and repetitive code generation to a cheaper worker model through named "modes" in its Backstage-based Portal. A Claude Code plugin (Shunt) uses hooks to block large file reads and redirect Claude to a bulk-reader script, plus a code-writer script that writes generated files straight to disk. On a 162K-line Java monorepo this cut Claude tokens by about 90% in bulk-read scenarios, with clear limits on what should be delegated.

## Key takeaways

- Token use reflects volume of text, not difficulty: reading many files to answer a short question, or emitting repetitive config, burns tokens on easy work.
- Route within a session: Claude asks the worker a narrow question about given file paths and gets a compact structured answer; the raw source never enters Claude's context.
- The code-writer takes a spec plus a reference file (for import style, fixtures, conventions) and writes output directly to the target path, so Claude never generates or ingests it.
- Instructions in CLAUDE.md were ignored too often; a PreToolUse hook that denies full reads over a threshold (default 350 lines) with a reason, while allowing offset/limit reads, made routing reliable. Scripts do the integration, skills explain usage.
- Results: one large file 33,684 to 5,737 Claude tokens; source plus test 75,990 to 4,148. Total cost still includes the worker's tokens.
- Limits: summaries are lossy and worker line numbers unreliable, so re-read exact code before editing; the worker missed a thread-safety bug, so keep debugging, architecture and safety-critical code with the main model; delegation adds latency.

## Links

- [Portal by Spotify cut my Claude Code token usage by 90%](https://portal.spotify.com/blog/portal-by-spotify-cut-my-claude-code-token-usage-by-90) — The original Spotify post (linked twice in the body and again in the references). It argues most of a coding agent's work is I/O such as bulk reads and boilerplate, routes that to a cheaper model through Portal's AiKA modes with the Shunt plugin for Claude Code, reports about 90% savings on bulk reads, and says edits, debugging and safety-critical reasoning should stay with the main model.
- [Hooks reference - Claude Code](https://code.claude.com/docs/en/hooks) — Reference for Claude Code hooks, commands or endpoints that run at lifecycle events; a PreToolUse hook can block a tool call by returning a deny decision with a reason, or by exiting with code 2.
- [How Claude Code works](https://code.claude.com/docs/en/how-claude-code-works) — Overview of Claude Code's agentic loop (gather context, act, verify), its built-in tool categories, what it can access such as CLAUDE.md and memory, sessions, and how the context window fills and is compacted.

## Packages and tools

- [Claude Code](https://code.claude.com/docs/en/how-claude-code-works) — Anthropic's terminal coding agent; Spotify kept it as the main agent and added hooks to stop large file reads. · area: ai-llm
- [Portal by Spotify](https://backstage.spotify.com/docs/portal) — Spotify's hosted developer portal built on Backstage, which runs the worker-model modes used for delegation. · area: devops-infra
- [Backstage](https://backstage.io) — Open-source developer portal framework that Portal is based on. · area: devops-infra
- [AiKA modes](https://backstage.spotify.com/docs/portal/core-features-and-plugins/aika/modes) — Declarative agents in Portal with their own instructions, model, parameters and optional MCP tools; the reader and code-writer roles are modes. · area: ai-llm
- [Shunt](https://github.com/sorantis/portal-ai-plugins/tree/add-shunt-claude/plugins/shunt) — Claude Code plugin that intercepts large reads and boilerplate generation and hands them to a worker model through Portal's CLI. · area: ai-llm
- [Gemini 2.5 Flash](https://ai.google.dev/gemini-api/docs/models) — Google's fast, low-cost model, used as the worker in Spotify's examples. · area: ai-llm
- [Model Context Protocol](https://modelcontextprotocol.io) — Protocol for exposing tools to agents; AiKA modes can attach MCP tools. · area: ai-llm

## Worth learning next

- Writing Claude Code hooks (PreToolUse) and skills to enforce your own context-saving workflows.
- Model routing and prompt caching strategies to cut LLM cost in agent pipelines.

## Source

- Issue on the web: https://blog.bytebytego.com/p/how-spotify-used-portal-to-reduce
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a25ba79d95ca1f8)
