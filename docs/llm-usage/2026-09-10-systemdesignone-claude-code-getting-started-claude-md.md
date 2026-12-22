---
title: "If you want to get started with Claude Code, read this"
source: "System Design One (Neo Kim)"
date: 2026-09-10
topic: llm-usage
tags: [claude-code, coding-agents, claude-md, permissions, context-engineering]
link: "https://newsletter.systemdesign.one/p/claude-code-claude-md-best-practices"
gmail_thread: "1a08b96737ff6872"
---

## Summary

Part 1 of a paid five-part "Claude Code 24/7" series, by guest author Gencay. The free preview explains Claude Code's agentic loop (gather context, act, verify), installing it, the five permission modes, mapping an unfamiliar repo in Plan mode, effort levels, and what belongs in CLAUDE.md. The section on building reusable skills is behind the paywall. Free preview only.

## Key takeaways

- Claude Code runs an agentic loop of gather context, take action, verify; not every task needs all three (a codebase question may only need context).
- Permission modes: Manual (ask before every change), Accept edits, Plan (plan first, then ask), Auto (the agent decides) and Bypass (no prompts). Leave bypass disabled while learning; it gets riskier the longer you work that way.
- To learn an unfamiliar repo, switch to Plan mode and ask it to map every folder and project into an artifact before touching code.
- Effort level controls thinking (and token use): default High fits most tasks, drop to Medium when tokens are tight, use the top level only for critical work.
- Put in CLAUDE.md what you would otherwise re-explain (build commands, naming conventions, repeated rules); leave out what the agent can read from code (folder layout, dependency lists) and long procedures (those belong in a skill). Keep it under about 200 lines, since longer files are followed less.
- Run `/context` occasionally and check CLAUDE.md is listed under memory files; if it isn't, the agent never saw it. `/init` generates a starter file.
- Shortcuts: Esc interrupts mid-task, Esc twice opens rewind to restore code, Ctrl+C clears the current input.

## Links

- [Claude Code CLAUDE.md best practices (Claude Code 24/7, part 1)](https://newsletter.systemdesign.one/p/claude-code-claude-md-best-practices) — The issue itself; links to the official CLAUDE.md docs, the desktop app and the guest author's newsletter are tracking redirects only (not read: paywall, free preview only).

## Packages and tools

- [Claude Code](https://github.com/anthropics/claude-code) — Anthropic's terminal coding agent; covers install, permission modes, effort levels, `/init`, `/context` and CLAUDE.md · area: ai-llm
- [VS Code](https://code.visualstudio.com/) — Editor used alongside the agent to view project files · area: utilities

## Worth learning next

- Turn a repeated task (for example, writing a newsletter note) into a Claude Code skill with clear triggers and tests.
- Hooks and subagents, covered in later parts of the series.

## Source

- Issue on the web: https://newsletter.systemdesign.one/p/claude-code-claude-md-best-practices
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a08b96737ff6872)
