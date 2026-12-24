---
title: "all 3 failed"
source: "Staying Ahead (Vaibhav Sisinty)"
date: 2026-03-23
topic: llm-usage
tags: [coding-agents, claude-code, cursor, benchmarks, context-compaction]
link: "https://www.stayingahead.com/p/failure-failure-failure"
gmail_thread: "19d1ad8972b172aa"
---

## Summary

A hands-on comparison of three coding models released within weeks of each other: GPT-5.4 at xhigh reasoning, Claude Opus 4.6 in Claude Code, and Cursor's Composer 2. All three got the same prompt on a multi-file Next.js app with a Postgres service layer, a Redis queue and a webhook handler: trace a challenge-completion request end to end and flag every silent failure. Each made a different kind of mistake, and the author's verdict is a tie: pick the model by workflow, not by leaderboard. The issue also lists three dev tools: Harbor, Claude API compaction and Claude Code Channels.

## Key takeaways

- The three failed differently: GPT-5.4 invented a queue call that doesn't exist and built on it without flagging doubt; Composer 2 also invented a call but noticed and said so two turns later; Opus 4.6 invented nothing but misread a 2-second polling loop as event-driven. How a model fails decides how much review its output needs.
- Real silent-failure patterns found: an XP write outside the DB transaction, a webhook fired before the commit confirms, a Redis dedup check whose error is swallowed, and a service that catches its own error and returns a default (so users silently get 0 XP).
- Asking one clarifying question first (sync or deferred work?) let Opus place failure modes correctly; it took 19 minutes vs about 10 for GPT-5.4 and 12 for Composer 2.
- Rough fit: GPT-5.4 for fast first exploration of an unfamiliar codebase, Opus 4.6 when accuracy matters most and time and budget allow, Composer 2 when you'll act on findings at once (it annotates code inline rather than writing a report).
- Benchmarks at the time: Opus 4.6 topped Terminal-Bench 2.0 and SWE-bench Verified; Composer 2 scored 61.7 on Terminal-Bench 2.0 and 73.7 on SWE-bench Multilingual (up from 65.9 for Composer 1.5).

## Links

- [Introducing Composer 2 (Cursor)](https://cursor.com/blog/composer-2) — Cursor's announcement of its first fully custom model trained for long-horizon coding, with its benchmark numbers. (not read: fetch limit)
- [Introducing Claude Opus 4.6 (Anthropic)](https://www.anthropic.com/news/claude-opus-4-6) — Release post; the issue highlights the 1M-token context window and agent teams in Claude Code. (not read: fetch limit)
- [Introducing GPT-5.4 (OpenAI)](https://openai.com/index/introducing-gpt-5-4/) — Release post for the model that folded Codex's coding ability into the main model. (not read: fetch limit)
- [Context compaction (Claude API docs)](https://platform.claude.com/docs/en/build-with-claude/compaction) — API feature that summarises older context automatically when a long-running agent nears its limit. (not read: fetch limit)
- [Channels (Claude Code docs)](https://code.claude.com/docs/en/channels) — Push messages, CI results, alerts and webhooks into a Claude Code session from an MCP server so it can react while you're away. (not read: fetch limit)
- [Reddit r/codex comment on model personalities](https://www.reddit.com/r/codex/comments/1rrul59/comment/oa26gvg/) — The comment the author agrees with, that the models have distinct personalities suited to different jobs. (not read: failed)
- [X post comparing GPT-5.4 xhigh and Opus 4.6](https://x.com/slow_developer/status/2032362273906573652) — The one-line framing that opens the issue: GPT-5.4 strong at coding, Opus better at architecture and bug hunting but "lazy". (not read: failed)

## Packages and tools

- [Harbor](https://github.com/laude-institute/harbor) — Official evaluation harness for Terminal-Bench 2.0, for benchmarking your own agent setup the way model vendors do. · area: testing
- [Cursor Composer 2](https://cursor.com/blog/composer-2) — Cursor's in-house coding model for long-horizon agentic tasks. · area: ai-llm
- [Claude Code](https://code.claude.com/docs/en/channels) — Anthropic's coding agent; new Channels feature feeds external events into a session. · area: ai-llm

## Worth learning next

- Run a small internal eval of coding agents on your own repo (with Harbor or a simple harness) instead of trusting public leaderboards.
- Audit a Node.js service for the silent-failure patterns above: writes outside transactions, side effects before commit, swallowed errors.

## Source

- Issue on the web: https://www.stayingahead.com/p/failure-failure-failure
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19d1ad8972b172aa)
