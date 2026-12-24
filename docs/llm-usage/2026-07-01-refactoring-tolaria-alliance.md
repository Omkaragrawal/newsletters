---
title: "Introducing the Tolaria Alliance!"
source: "Refactoring"
date: 2026-07-01
topic: llm-usage
tags: [ai-coding-agents, code-health, quality-gates, git-hooks, ci, codex]
link: "https://refactoring.fm/p/introducing-the-tolaria-alliance"
gmail_thread: "19f1d836c7b7afe7"
---

## Summary

Luca Rossi gives a status update on Tolaria, his open-source notes app built mostly with AI agents (about 18K GitHub stars, 100K+ downloads, new native spreadsheets), and announces open-source sponsorships from four tools he already uses. Most of the post is how each tool fits his control system for AI-written code: guides (AGENTS file and skills, not reliable), gates (deterministic checks that block bad code) and guards (daily fallback fixes). CodeScene and Codacy act as hard local gates, CircleCI runs the heavy hooks remotely, and Unblocked gives the agent indexed project history. Note the sponsorship context when weighing the tool praise.

## Key takeaways

- Prefer gates over guides for AI-written code: instructions in AGENTS.md may be ignored, while a deterministic check in a hook cannot be skipped, so express as many rules as possible as gates.
- Code-health ratchet: new code must score 10/10 in CodeScene to commit, edits to old code must leave the file's score equal or higher (boy scout rule), and after any improvement the agent raises the threshold; after four months the whole codebase sits at 10/10.
- Codacy, through its MCP server, is a blocking pre-push gate: new code must have zero issues, and touching old code means fixing its existing issues too.
- Running the full test suite (including Playwright) in local hooks gives agents fast feedback but hogs the machine (about 15 minutes, worktrees crash); running those hooks remotely in CircleCI "Chunk Sidecars" cut it to about 4 minutes and allowed parallel worktrees.
- A context engine indexing GitHub (code, ADRs, change history) and Sentry answered "how do we do X" questions faster and more accurately than the agent's grep-and-fetch, and the agent itself queries it over MCP for past decisions.
- Codacy's Verity beta aims to keep a knowledge base of past decisions so agents can be checked against ADRs.

## Links

- [Tolaria](https://github.com/refactoringhq/tolaria) — The open-source notes app the workflow is built around. (not read: fetch limit)
- [Tolaria AGENTS.md](https://github.com/refactoringhq/tolaria/blob/main/AGENTS.md) — The agent instructions file that shows which tools and hooks the project uses. (not read: fetch limit)
- [CodeScene](https://codescene.com/) — Code-health scoring (20+ factors) and git-history hotspot analysis, used as a commit gate. (not read: fetch limit)
- [Codacy](https://www.codacy.com) — Issue-level static analysis across security, performance and error-prone code, used through its MCP as a pre-push gate. (not read: fetch limit)
- [CircleCI](https://circleci.com/) — CI provider whose Chunk Sidecars run local hooks in remote environments. (not read: fetch limit)
- [Unblocked](https://getunblocked.com/) — Context engine that indexes sources like GitHub, Slack, Notion and Sentry for questions by people and agents. (not read: fetch limit)

## Packages and tools

- [Tolaria](https://github.com/refactoringhq/tolaria) — Open-source markdown notes app; now supports native spreadsheets with Excel-compatible formulas. · area: utilities
- [CodeScene](https://codescene.com/) — Code health scoring and hotspot analysis; used as a 10/10 commit gate. · area: build-tooling
- [Codacy](https://www.codacy.com) — Static analysis and security issues with an MCP server; Verity beta tracks past decisions. · area: security
- [CircleCI](https://circleci.com/) — CI service; Chunk Sidecars run local validation hooks remotely. · area: devops-infra
- [Unblocked](https://getunblocked.com/) — Context engine over code, docs and tools, queried by agents via MCP. · area: ai-llm
- [husky](https://www.npmjs.com/package/husky) — Git hooks manager used to run checks before commits and pushes. · area: build-tooling
- [Playwright](https://www.npmjs.com/package/playwright) — Browser end-to-end testing; the heaviest part of the suite. · area: testing
- [Sentry](https://sentry.io) — Error monitoring connected to the context engine. · area: observability
- [Codex](https://github.com/openai/codex) — The coding agent driving the workflow. · area: ai-llm

## Worth learning next

- Turning team conventions into deterministic gates (lint rules, complexity limits, coverage ratchets) in Husky hooks or CI for a Node.js repo.
- Code health and hotspot analysis from git history (Adam Tornhill's "Your Code as a Crime Scene" ideas).
- Using ADRs as machine-readable context for coding agents.

## Source

- Issue on the web: https://refactoring.fm/p/introducing-the-tolaria-alliance
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19f1d836c7b7afe7)
