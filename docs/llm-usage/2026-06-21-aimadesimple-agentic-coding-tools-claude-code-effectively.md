---
title: "How to use Agentic Coding Tools like Claude Code or Codex Effectively"
source: "Artificial Intelligence Made Simple"
date: 2026-06-21
topic: llm-usage
tags: [claude-code, context-engineering, claude-md, coding-agents, permissions, subagents]
link: "https://www.artificialintelligencemadesimple.com/p/how-to-use-agentic-coding-tools-like"
gmail_thread: "19eeb6fb8245ce84"
---

## Summary

Devansh republishes his long guide to Claude Code, built from about 300 hours of testing across real deployments. The core claim is that results depend on context orchestration, not prompt wording: everything (files, CLAUDE.md, tool output, MCP tool definitions, chat history) competes for one finite window. The guide covers why the terminal-first design is a strength (shell tools, headless mode, parallel worktrees), how to set the autonomy dial, a lean CLAUDE.md, MCP and slash commands, context hygiene commands, common failure modes and their fixes, and workflows: explore-plan-code-commit, TDD loops, visual feedback, parallel instances, writer-reviewer splits, headless automation and checklist-driven work.

## Key takeaways

- Agent quality drops after about 15 to 20 turns on one task (repetition, instruction drift, claims of work not done); treat that as a hard limit and reset, decompose, or externalise state into commits and a checklist file.
- Keep CLAUDE.md under about 50 lines with build and test commands, key paths and non-obvious gotchas; models try to use everything they are given (the "Chekhov's gun" effect), so style guides and generic advice make results worse. Leave style to linters.
- Compact proactively at about 70% of the context rather than waiting for auto-compaction at 95%, `/clear` between unrelated tasks, and check `/context` to see what is eating the window (unused MCP servers add tool definitions to every session).
- Fix premature execution with staging: "read and understand, don't write code", then "propose a plan", then implement; specify the what, stay loose on the how.
- Configure autonomy deliberately: an allowlist in `.claude/settings.json` (edits, git, test and build commands, deny destructive ones) or skip-permissions in a version-controlled repo, ideally inside a container without network access.
- Use separate contexts for quality: a fresh instance reviews code more critically than the one that wrote it, and subagents keep exploration out of the main context.

## Links

- [How to use Agentic Coding Tools like Claude Code or Codex Effectively](https://www.artificialintelligencemadesimple.com/p/how-to-use-agentic-coding-tools-like) — The full guide, including the setup checklist and workflow diagrams. (not read: fetch limit)
- The earlier prompting guide on "semantic neighbourhoods" (how instructions steer a model toward good regions of its latent space) is referenced through a tracking link only. (not read: link not resolved)

## Packages and tools

- [Claude Code](https://github.com/anthropics/claude-code) — Terminal coding agent; headless `-p` mode, `--allowedTools`, `--output-format json`, slash commands in `.claude/commands/`. · area: ai-llm
- [gh](https://cli.github.com/) — GitHub CLI the agent can use for issues and PRs. · area: cli-terminal
- [ripgrep](https://github.com/BurntSushi/ripgrep) — Fast code search available to a terminal agent. · area: cli-terminal
- [jq](https://jqlang.org/) — JSON processing in shell pipelines. · area: cli-terminal
- [Puppeteer](https://www.npmjs.com/package/puppeteer) — Browser automation used via MCP for screenshots in visual feedback loops. · area: testing
- [Sentry](https://sentry.io/) — Error monitoring the agent can query through MCP while debugging. · area: observability
- [Augment Code](https://www.augmentcode.com/) — Suggested for generating documentation for large undocumented codebases. · area: ai-llm

## Worth learning next

- A lean CLAUDE.md and `.claude/settings.json` allowlist for a Node.js service (npm scripts, git, test runner).
- Running parallel agents with git worktrees and a writer-reviewer split in CI with headless mode.

## Source

- Issue on the web: https://www.artificialintelligencemadesimple.com/p/how-to-use-agentic-coding-tools-like
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19eeb6fb8245ce84)
