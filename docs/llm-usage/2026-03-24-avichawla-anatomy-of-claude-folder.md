---
title: "Anatomy of the .claude/ Folder"
source: "Daily Dose of Data Science (Avi Chawla)"
date: 2026-03-24
topic: llm-usage
tags: [claude-code, claude-md, agent-skills, subagents, agent-permissions]
link: "https://blog.dailydoseofds.com/p/anatomy-of-the-claude-folder"
gmail_thread: "19d1c33c27319321"
---

## Summary

A practical tour of every file Claude Code reads from the `.claude/` folders. There are two: the project folder (committed, shared team config) and `~/.claude/` (personal preferences, session history and auto-memory). The post covers CLAUDE.md and CLAUDE.local.md, modular and path-scoped `rules/`, custom slash `commands/`, auto-invoked `skills/`, subagent personas in `agents/`, and `settings.json` permission lists, then gives a five-step setup order.

## Key takeaways

- CLAUDE.md is the highest-leverage file: it loads into the system prompt every session. Put build/test/lint commands, key architecture choices, conventions and gotchas in it; leave out linter rules, linkable docs and theory. Keep it under about 200 lines, or adherence drops.
- Split a crowded CLAUDE.md into `.claude/rules/*.md`; a `paths:` glob in a rule's frontmatter loads it only when Claude touches matching files (for example `src/api/**/*.ts`).
- Commands wait for you; skills trigger themselves. A file in `.claude/commands/` becomes a slash command, can inject live shell output with the `` !`cmd` `` syntax and takes `$ARGUMENTS`. A skill is a folder with `SKILL.md` (name, description, allowed tools) plus supporting files, picked up when the task matches its description.
- Subagents in `.claude/agents/` run in their own context window with a restricted tool list and their own model (a cheap model for read-only exploration), so the main session isn't flooded with intermediate tokens.
- `settings.json` has `allow` (runs without asking), `deny` (always blocked, such as `rm -rf`, `curl`, reading `.env`) and an implicit middle where Claude asks. Add the `$schema` line for editor validation.
- `CLAUDE.local.md` and `settings.local.json` hold personal overrides and are gitignored automatically.

## Links

- [Anatomy of the .claude/ folder (web version)](https://blog.dailydoseofds.com/p/anatomy-of-the-claude-folder) — The full post with folder diagrams. The mail has no other content links; its only other links are a sponsor guide and account links. (not read: fetch limit)

## Packages and tools

- [Claude Code](https://code.claude.com/docs/en/overview) — Anthropic's coding agent; the post documents its project and global config folders. · area: ai-llm
- [Claude Code settings JSON schema](https://json.schemastore.org/claude-code-settings.json) — Schema referenced from `settings.json` for autocomplete and validation. · area: build-tooling

## Worth learning next

- Write a sub-200-line CLAUDE.md for a Node.js/Express service, then move API and testing rules into path-scoped rule files.
- Build a read-only code-review subagent and a deny list for `.env` and destructive shell commands.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/anatomy-of-the-claude-folder
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19d1c33c27319321)
