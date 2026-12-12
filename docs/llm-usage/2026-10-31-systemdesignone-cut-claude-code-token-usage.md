---
title: "How to Cut Your Claude Code Token Usage"
source: "System Design One"
date: 2026-10-31
topic: llm-usage
tags: [claude-code, context-window, context-engineering]
link: "https://newsletter.systemdesign.one/p/claude-code-token-usage"
gmail_thread: "1a192b1e71a76ab1"
---

## Summary

A guest post (part 5 of a Claude Code series) on managing Claude Code's context window as a budget tied to daily and weekly usage limits. It explains why very long conversations waste limits through repeated compaction and lose earlier instructions. It recommends moving project knowledge out of the chat into CLAUDE.md files, nested per-folder files, Auto Memory and path-scoped rules. It ends with "compound engineering": turning repeated corrections into rules and repeated workflows into skills. The email is the free part of a subscriber post and stops before the token audit and skill comparisons.

## Key takeaways

- Everything in the session (prompts, files, connected tools, CLAUDE.md, system instructions) uses the same context budget, and heavier models use up limits faster.
- Compaction is a lossy summary, so instructions typed early may not survive. CLAUDE.md is reread from disk each session and is never compacted away.
- When Claude compacts every few messages or forgets rules from an hour ago, start a new conversation. First ask it to summarise the session in five sentences after asking you five questions about what matters, then paste that summary into the new chat.
- Use `/clear` to reset context, `/compact <focus>` to condense with direction, and `/context` to see what is filling the window.
- For big projects, keep the root CLAUDE.md short and point to a CLAUDE.md in each folder, read only when working there. Add `.claude/rules/` files with a `paths` field so, for example, API conventions load only for API files. Auto Memory (edit with `/memory`) records what Claude learns from your corrections.
- When a correction repeats twice, make it a rule. When a workflow repeats twice, make it a skill. Watch that the setup meant to save tokens does not start costing more than it saves.

## Links

- [How to Cut Your Claude Code Token Usage](https://newsletter.systemdesign.one/p/claude-code-token-usage) — The post itself, which has no outbound content links; the free part covers treating the context window as a budget, when to restart a conversation, nested CLAUDE.md files, Auto Memory, path-scoped rules and turning repeated corrections into rules and skills, while the token audit and skill comparisons are for paid subscribers.

## Packages and tools

- [Claude Code](https://docs.anthropic.com/en/docs/claude-code/overview) — Anthropic's agentic coding CLI; the post covers its /clear, /compact, /context and /memory commands, CLAUDE.md files and .claude/rules/ files. · area: ai-llm

## Worth learning next

- Writing effective CLAUDE.md and path-scoped rules for a Node.js/TypeScript monorepo (build, test, lint commands and service boundaries).
- Context engineering for your own LLM features: summarising and trimming conversation history and loading instructions per task.
- Measuring token usage and cost per task when using coding agents, to compare workflows objectively.

## Source

- Issue on the web: https://newsletter.systemdesign.one/p/claude-code-token-usage
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a192b1e71a76ab1)
