---
title: "[GUIDE] /ultrareview"
source: "Staying Ahead"
date: 2026-04-20
topic: llm-usage
tags: [claude-code, ai-code-review, subagents, mcp]
link: "https://newsletter.stayingahead.com/p/guide-ultrareview"
gmail_thread: "19daaecb77a7e1e9"
---

## Summary

Vaibhav Sisinty tests Claude Code's /ultrareview, launched with Opus 4.7, against the regular /review on a Python PR seeded with seven deliberate flaws. /ultrareview uploads the diff to Anthropic's cloud, runs parallel reviewer subagents from different angles, then spawns a validator per finding that must reproduce the bug before it is shown. The issue also lists three dev tools of the week: Microsoft Agent Framework 1.0, subagents in Gemini CLI and MCP Server Cards.

## Key takeaways

- The trust problem in AI review is precision, not recall: /ultrareview only surfaces findings a validator subagent has independently reproduced (reportedly at a confidence bar of 8/10), so you get fewer, actionable results.
- Score on the seeded PR: /review caught 3 of 7 with two style-only false positives; /ultrareview caught 7 of 7 over two runs (6 on the first) with zero false positives.
- /ultrareview gave reproductions and context /review lacked: which record an off-by-one pagination bug drops, the exact interleaving behind a lost write in an async cache-warming race, and two more fragile f-string SQL calls next to the injectable one.
- /review missed an `except Exception: pass` around a Kafka producer call, a silent message-loss bug that only shows up in production; swallowed exceptions around producers are worth a lint rule.
- Cost and speed: 5 to 10 minutes per review as a background task, 3 free runs per billing cycle on Pro and Max then extra usage, so save it for auth, payments, migrations and data handling, not small refactors or config; it still won't judge architecture.

## Links

### DevTools of the week

- [Microsoft Agent Framework 1.0](https://devblogs.microsoft.com/agent-framework/microsoft-agent-framework-version-1-0/) — The stable release that merges Semantic Kernel and AutoGen into one API for .NET and Python, with MCP support, A2A 1.0 coming and long-term support. (not read: fetch limit)
- [Subagents have arrived in Gemini CLI](https://developers.googleblog.com/subagents-have-arrived-in-gemini-cli/) — Define specialist agents as markdown files with YAML frontmatter and delegate with @agent_name; each gets its own context window. (not read: fetch limit)
- [MCP Server Card charter](https://modelcontextprotocol.io/community/server-card/charter) — A standard for publishing MCP server metadata at a .well-known URL so registries and clients can discover capabilities before connecting. (not read: fetch limit)

### /ultrareview

- [Claude Code docs: /ultrareview](https://code.claude.com/docs/en/ultrareview) — Official docs for running /ultrareview on a branch or PR number. (not read: fetch limit)

## Packages and tools

- [Claude Code /ultrareview](https://code.claude.com/docs/en/ultrareview) — Cloud multi-agent code review with per-finding verification. · area: ai-llm
- [Microsoft Agent Framework](https://github.com/microsoft/agent-framework) — Multi-agent SDK for .NET and Python unifying Semantic Kernel and AutoGen; 1.0 released. · area: ai-llm
- [Gemini CLI](https://github.com/google-gemini/gemini-cli) — Google's terminal coding agent; adds subagents. · area: ai-llm

## Worth learning next

- Add a lint rule (ESLint `no-empty` plus a custom check) that fails on swallowed errors around Kafka producer `send` calls in Node.js services.
- Borrow the verify-before-report pattern for your own agent pipelines: a second agent or test that must reproduce each finding before a human sees it.

## Source

- Issue on the web: https://newsletter.stayingahead.com/p/guide-ultrareview
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19daaecb77a7e1e9)
