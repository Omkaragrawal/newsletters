---
title: "How Codex is built"
source: "The Pragmatic Engineer"
date: 2026-02-17
topic: ai-engineering
tags: [coding-agents, agent-loop, codex, rust, ai-code-review, agents-md]
link: "https://newsletter.pragmaticengineer.com/p/how-codex-is-built"
gmail_thread: "19c6cb86e8305670"
---

## Summary

A deep dive, based on interviews with Codex lead Thibault Sottiaux, researcher SQ Mah and data-infra head Emma Tang, into how OpenAI builds its Codex coding agent (over a million weekly developers, usage up 5x since January, a new macOS app and GPT-5.3-Codex). It covers the origin as an "autonomous software engineer" goal for 2025, why the CLI is written in Rust and open source, how the agent loop and context compaction work, the sandbox-by-default stance, and the team's own practices: Codex writes over 90% of its own code, engineers run 4-8 parallel agents, 100+ internal skills, and tiered AI code review. The email cuts off at the research section (paid post).

## Key takeaways

- Language choice set the engineering bar: Rust for performance at massive scale, correctness through strong typing and memory safety, very few dependencies they can audit (versus building on npm packages they may not fully understand), and portability down to embedded targets, even though models wrote Rust less well at first.
- The agent loop is a state machine: assemble the prompt (system rules, tool list including MCP servers, user input, AGENTS.md, environment info), stream inference, execute tool calls and feed results or errors back, repeat until a final assistant message.
- Compaction: past a token threshold, a special Responses API endpoint replaces the history with a smaller representation, avoiding quadratic attention cost on long sessions.
- Sandbox network and filesystem access by default, even at some cost to adoption, because many users are not technical enough to judge the risk; experts can loosen it in config.
- Tiered code review: a bespoke review model runs on every PR moving from draft to review (via a GitHub webhook) with ~9 in 10 comments valid; non-critical code may merge after AI review, while the core agent and open-source parts always get human review.
- Structure the repo so the agent can't help but succeed: tests, clear module boundaries and explicit validation commands in AGENTS.md let tasks run 20-60 minutes and self-correct on failing tests. Nightly Codex runs leave proposed fixes for the morning.
- Skills worth copying: a security best-practices skill that checks each rule and patches gaps, a "yeet" skill that turns a change into a draft PR with title and description, and a Datadog skill that triages alerts and drafts fixes.

## Links

- [Codex open-source repository](https://github.com/openai/codex) — The Rust core agent and CLI, released as open source. (not read: fetch limit)
- [Unrolling the Codex agent loop](https://openai.com/index/unrolling-the-codex-agent-loop) — Michael Bolin's post on the internals of the Codex agent loop. (not read: fetch limit)
- [How Claude Code is built](https://newsletter.pragmaticengineer.com/p/how-claude-code-is-built) — The earlier Pragmatic Engineer deep dive on Claude Code (TypeScript, "on distribution"), the natural comparison point. (not read: fetch limit)
- [AGENTS.md](https://agents.md/) — The open format for repository instructions aimed at coding agents. (not read: fetch limit)
- [Ratatui](https://github.com/ratatui/ratatui) — Rust terminal UI library whose maintainer joined the Codex team. (not read: fetch limit)
- [Vesuvius Challenge](https://scrollprize.org/) — The Herculaneum scroll-reading contest where SQ Mah placed second, his route from software engineering into research. (not read: fetch limit)

## Packages and tools

- [Codex](https://github.com/openai/codex) — OpenAI's coding agent (CLI, VS Code extension, macOS app), shipped several times a week via npm and Homebrew. · area: ai-llm
- [@openai/codex](https://www.npmjs.com/package/@openai/codex) — npm distribution of the Codex CLI. · area: cli-terminal
- [Ratatui](https://github.com/ratatui/ratatui) — Rust library for terminal user interfaces. · area: cli-terminal
- [Datadog](https://www.datadoghq.com/) — Observability platform the team's skill connects to for alert triage. · area: observability

## Worth learning next

- Write an AGENTS.md for a Node.js service with test, lint and run commands, and measure how often an agent self-corrects.
- Context compaction strategies for long-running agents you build (summarise, drop tool outputs, checkpoint).
- A tiered review policy: which paths require human review and which can merge after automated review.

## Source

- Issue on the web: https://newsletter.pragmaticengineer.com/p/how-codex-is-built
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19c6cb86e8305670)
