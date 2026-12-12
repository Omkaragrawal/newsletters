---
title: "The Second Brain Guide: How to Stop Re-Explaining Yourself to Claude (Full Build)"
source: "Second Brain"
date: 2026-11-17
topic: llm-usage
tags: [claude-code, context-engineering, knowledge-base, hooks, agent-memory]
link: "https://secondbrainn.substack.com/p/the-second-brain-guide-how-to-stop"
gmail_thread: "1a1e9a32135d8817"
---

## Summary

A practical build of the "LLM wiki" pattern: a folder of raw sources, a model-maintained wiki of linked markdown pages, and a CLAUDE.md of rules, so each Claude Code session continues from the last instead of starting cold. It gives ingest/query/lint prompts, shows how to point every project at one shared vault, and adds a non-LLM Python linter wired in through Claude Code hooks to catch fabricated quotes, broken links and stale pages. It ends with an honest list of where the pattern breaks (it includes a plug for the author's paid template, which is not needed).

## Key takeaways

- Three layers: `raw/` (read-only sources), `wiki/` (model-written pages), `CLAUDE.md` (conventions); three operations: ingest, query (file good answers back), lint.
- Require every hard claim to carry an exact quote plus source path so a plain script can verify it word-for-word; a model checking its own wiki tends to agree with itself.
- Enforce rules with configuration, not prompts: permission deny rules on `Edit(raw/**)`, a PostToolUse hook that runs the linter after wiki edits, a SessionStart hook that loads a small `hot.md`.
- Use one shared vault across projects, referenced from each project's CLAUDE.md, and keep the always-loaded context small; `@`-imports cost as much context as pasting the file.
- Track ingested files by hash so ingest is incremental and stale pages are flagged when sources change; commit after every ingest so a bad one is a single revert.
- Limits: little value below ~50-100 sources, bad sources spread to many pages, and the linter checks structure, not truth.

## Links

- [The Second Brain Guide: How to Stop Re-Explaining Yourself to Claude (Full Build)](https://secondbrainn.substack.com/p/the-second-brain-guide-how-to-stop) — The guide itself; it names several projects and docs but links none of them apart from the author's own product, walking through the raw/wiki/CLAUDE.md layout, ingest, query and lint prompts, and a hook-driven Python linter.

## Packages and tools

- [Claude Code](https://github.com/anthropics/claude-code) — Anthropic's terminal coding agent; the guide uses its CLAUDE.md, permission rules and hooks · area: ai-llm
- [Obsidian](https://obsidian.md) — Markdown note app used as the shared vault · area: utilities
- [Obsidian Web Clipper](https://obsidian.md/clipper) — Browser extension for saving web pages into raw/ · area: utilities
- [Obsidian Local REST API](https://github.com/coddingtonbear/obsidian-local-rest-api) — Obsidian plugin that exposes the vault over HTTP for agents · area: utilities
- [claude-obsidian](https://github.com/AgriciDaniel/claude-obsidian) — Claude Code plugin that turns a vault into an AI-maintained wiki with citations and link checks · area: ai-llm
- [obsidian-second-brain](https://github.com/eugeniughelbur/obsidian-second-brain) — Toolkit of vault commands giving Claude Code, Codex and other agents persistent markdown memory · area: ai-llm
- [obsidian-skills](https://github.com/kepano/obsidian-skills) — Agent skills from Obsidian's creator that teach agents Obsidian Markdown, Bases, JSON Canvas and the CLI · area: ai-llm
- [second-brain-starter](https://github.com/coleam00/second-brain-starter) — Claude Code skill and templates that turn a questionnaire into a phased build plan for a personal assistant · area: ai-llm
- [Git](https://git-scm.com) — Version control used to commit after every ingest so a bad one is one revert · area: cli-terminal

## Worth learning next

- Claude Code hooks and permission rules for enforcing guardrails in your own repos.
- Designing a small always-loaded context file vs on-demand retrieval for coding agents.

## Source

- Issue on the web: https://secondbrainn.substack.com/p/the-second-brain-guide-how-to-stop
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a1e9a32135d8817)
