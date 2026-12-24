---
title: "Pi: a coding agent you can actually modify"
source: "newline"
date: 2026-07-11
topic: llm-usage
tags: [coding-agents, agent-harness, context-window, typescript, agent-tools]
link: ""
gmail_thread: "19f4dd034f262d38"
---

## Summary

A short piece on Pi, Mario Zechner's MIT-licensed coding agent, which is built around what it leaves out: no MCP, no sub-agents, no permission popups, no plan mode, no built-in to-dos and no background shell. Pi is less capable than Claude Code or Cursor out of the box, but its tiny core makes it easy to see and change. Each missing feature can be added with a short TypeScript extension. The second half of the mail promotes newline's paid weekly AI engineering sessions.

## Key takeaways

- Pi's core is four tools (read, bash, edit, write); the system prompt plus tool definitions fit in under 1,000 tokens, leaving nearly the whole context window for your task.
- Four tools are enough because bash reaches everything else on the machine.
- Hidden sub-agents are a "black box within a black box": you never see their prompt, tools or decisions, which is the argument for leaving them out.
- Extensions are plain TypeScript files with no build step: drop one in the extensions folder and run /reload in the live session.
- Three hooks cover the missing features: add a tool, rewrite the system prompt before each run, and block a tool call before it executes (your own permission gate).
- Choosing a changeable agent over the top-scoring one pays off because small custom tweaks to how you work add up.

## Packages and tools

- [Pi](https://github.com/badlogic/pi-mono) — Minimal, MIT-licensed coding agent by Mario Zechner, extended through TypeScript files. · area: ai-llm
- [Claude Code](https://www.anthropic.com/claude-code) — Anthropic's coding agent, named as more capable out of the box. · area: ai-llm
- [Cursor](https://cursor.com/) — AI code editor, named as more capable out of the box. · area: ai-llm

## Worth learning next

- Write a small Pi extension that blocks risky shell commands, to understand agent tool-call hooks.
- Compare how much of the context window your current coding agent's system prompt and tools take.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19f4dd034f262d38)
