---
title: "You Won’t Use Claude The Same Way After Understanding This Folder"
source: "System Design One"
date: 2026-06-24
topic: llm-usage
tags: [claude-code, claude-md, agent-instructions, mcp, claude-cowork]
link: "https://newsletter.systemdesign.one/p/claude-folder"
gmail_thread: "19efa3c10a2145e4"
---

## Summary

A guest post by Ilia Karelin mapping the hidden `.claude` folder that controls Claude Code: instructions,
permissions, reusable commands, hooks, memory and MCP servers, and how Claude Desktop and Cowork keep similar
state elsewhere. The free part covers the global vs project folder layering, what to commit to git, and how to
write a short, effective CLAUDE.md. The rest (skills and commands, hooks, memory, startup sequence, common mistakes)
is behind the paywall.

## Key takeaways

- If removing a line from CLAUDE.md wouldn't change Claude's behaviour, delete it; long files weaken adherence and rules near the bottom get ignored.
- Two layers: `~/.claude/` applies to every session, the project `.claude/` overrides it where they conflict; CLAUDE.md sits at the project root, not inside `.claude/`.
- Commit CLAUDE.md, `.claude/settings.json`, `.claude/commands/` and `.claude/rules/` so every clone gets the same setup; gitignore `.claude/settings.local.json`.
- `.claude/rules/*.md` are loaded automatically and can be scoped to folders (e.g. API conventions only under `src/api/`); `@` imports keep CLAUDE.md short but still count against context.
- CLAUDE.md files stack: global, project root, then subfolders being worked in. CLAUDE.local.md is deprecated in favour of `@` imports.
- Put in only what Claude can't infer: invisible architecture rules, environment/workflow facts (test runner, deploy, failing setup steps) and hard boundaries marked IMPORTANT / YOU MUST.
- Project-only MCP servers go in `.mcp.json` at the root; global ones in `~/.claude/settings.json`. Run `/init` to generate a starter CLAUDE.md.

## Packages and tools

- [Claude Code](https://github.com/anthropics/claude-code) — Anthropic's terminal coding agent configured through `.claude/` and CLAUDE.md. · area: ai-llm
- [CodeRabbit](https://www.coderabbit.ai/) — Sponsor: AI PR review; its Review view reorders a PR into layers and cohorts with semantic diffs. · area: ai-llm

## Worth learning next

- Writing team-shared Claude Code settings, rules and slash commands for a Node.js monorepo.
- Claude Code hooks and permission settings to block risky commands.

## Source

- Issue on the web: https://newsletter.systemdesign.one/p/claude-folder
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19efa3c10a2145e4)
