---
title: "The Second Brain Guide: How to Stop Re-Explaining Yourself to Claude (Full Build)"
source: "Second Brain"
date: 2026-11-17
topic: llm-usage
tags: [claude-code, context-engineering, knowledge-base, hooks, agent-memory]
link: "https://secondbrainn.substack.com/p/the-second-brain-guide-how-to-stop"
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

## Worth learning next

- Claude Code hooks and permission rules for enforcing guardrails in your own repos.
- Designing a small always-loaded context file vs on-demand retrieval for coding agents.
