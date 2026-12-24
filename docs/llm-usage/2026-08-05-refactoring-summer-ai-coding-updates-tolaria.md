---
title: "Summer AI Coding Updates ☀️"
source: "Refactoring"
date: 2026-08-05
topic: llm-usage
tags: [ai-coding, agent-workflows, quality-gates, code-quality, open-source]
link: "https://refactoring.fm/p/summer-ai-coding-updates"
gmail_thread: "19fd0c0bbb8be947"
---

## Summary

Luca Rossi's monthly update on how he builds Tolaria, his open-source Markdown knowledge-base app, largely with coding agents. The free part recaps his workflow (backlog traffic control, "guides, gates and guards", the tools he uses, ADRs) and the month's product work, framed as a barbell strategy: hardening editor basics on one side, ambitious moonshots such as HTML blocks that read note properties on the other. The sections on performance work, forking open source, custom gates for agents and using GPT 5.6 are behind the paywall.

## Key takeaways

- Split product effort barbell-style: spend most time hardening the core experience (performance, editor basics) and a slice on ambitious experiments, and avoid the middle.
- Scale agent coding with three layers: guides (AGENTS.md, task skills) loaded before work, gates (deterministic checks that block bad output mid-task) and guards (fallback procedures for what slips through).
- Wire quality tools in as agent gates, not just CI: code-health checks per commit, quality and security checks before push, and fast remote test runs (he reports CircleCI sidecars cut test runs from 15 to 4 minutes).
- Feed every input (GitHub issues, a feature-request board, PRs, crash reports) into one prioritised backlog that agents can pull work from.
- Have the agent write and maintain ADRs; he reports 40+ ADRs plus three summary docs (architecture, abstractions, getting started) that give agents durable context.
- Reusing one formula system (spreadsheet-style references to note properties) across features let a "moonshot" HTML block ship cheaply.

## Links

- [Tolaria](http://tolaria.md/) — Free, open-source app for Markdown knowledge bases with note relationships, Git, local agents and direct model-provider connections, no account needed.
- [Introducing the Tolaria Alliance](https://refactoring.fm/p/introducing-the-tolaria-alliance) — The four sponsor partnerships that fund Tolaria and how he uses each tool: CodeScene as a code-health commit gate, Codacy to block issues before push, CircleCI remote sidecars for faster tests, Unblocked to search past decisions and ADRs.
- [Barbell strategy](https://en.wikipedia.org/wiki/Barbell_strategy) — The investing idea he borrows: hold only very short and very long maturities and skip the middle.
- [How I run the Tolaria project](https://refactoring.fm/p/how-i-run-the-tolaria-project) — Bugs in GitHub Issues, features on a separate board, PRs and crash reports all feeding one backlog agents take work from. (paywalled after the inputs section)
- [Guides, gates and guards](https://refactoring.fm/i/200102476/guides-gates-and-guards) — Guides are the instructions an agent loads first, gates are deterministic blocking checks during the task, guards are fallbacks that catch the rest. (paywalled after the intro)
- [Updates to my AI Coding Workflow: ADRs](https://refactoring.fm/i/193368488/adrs) — Claude Code writes the ADRs and summary docs; the detailed ADR process is paywalled.

## Packages and tools

- [Tolaria](http://tolaria.md/) — Open-source Markdown knowledge-base app with agent and MCP support; added block selection, collapsible headings and HTML blocks this month · area: utilities
- [CodeScene](http://codescene.com/) — Code-health analysis used as a commit gate for agent-written code · area: build-tooling
- [Codacy](https://codacy.com/) — Code quality and security scanning before push · area: security
- [Unblocked](https://getunblocked.com/) — Searches codebase, ADRs, issues and commit history for humans and agents · area: ai-llm
- [CircleCI](http://circleci.com/) — CI with local validation and remote sidecars; Tolaria migrated to it this month · area: devops-infra

## Worth learning next

- Turning lint, tests and code-health checks into hooks that run inside a coding-agent session.
- Writing ADRs with an agent for a Node.js service so later sessions inherit the decisions.

## Source

- Issue on the web: https://refactoring.fm/p/summer-ai-coding-updates
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19fd0c0bbb8be947)
