---
title: "My AI Coding Workflow"
source: "Refactoring"
date: 2026-06-03
topic: llm-usage
tags: [ai-coding, agents-md, coding-agents, tdd, codex]
link: "https://refactoring.fm/p/my-ai-coding-workflow-b09"
gmail_thread: "19e8c5004026dfae"
---

## Summary

Luca Rossi's June update on how he builds Tolaria, his open-source app, almost entirely with coding agents about two hours a day. He shares the project's health numbers a month after launch and introduces a three-part model for what you feed an agent: Guides (instructions it starts from), Gates (deterministic checks that block bad output mid-work) and Guards (fallback procedures that catch what slips through). He also says he moved from Claude to Codex and cut monthly cost by more than 90%. The free part covers the numbers and the Guides section; Gates, Guards, the Codex move and costs are paywalled (partial).

## Key takeaways

- Think of agent inputs in three sequential layers: Guides set the starting context, Gates steer work in progress with deterministic checks, Guards are the last defence against slow quality decay.
- AGENTS.md and skills are both just instructions; for a simple dev process one well-kept AGENTS.md can beat a pile of skills, and benchmarks don't settle which is better.
- His key AGENTS.md rules: strict TDD (red, green, refactor), the boy scout rule measured before and after with CodeScene and Codacy, reuse shadcn/ui and the design tokens for UI, and extract and translate every new string.
- A month after launch: 417 issues closed vs 6 open, 306 PRs closed vs 14 open, about a 1-day average bug fix, 99.1% crash-free sessions in Sentry, around 28 commits a day, 150K LOC plus about 100K LOC of tests, with no felt drop in velocity.

## Links

- [Introducing Tolaria](https://refactoring.fm/p/introducing-tolaria) — The launch post for Tolaria, the open-source project the workflow is built around. (not read: fetch limit)
- [Tolaria](http://tolaria.md/) — The project's own site. (not read: fetch limit)
- [How I run the Tolaria project](https://refactoring.fm/p/how-i-run-the-tolaria-project) — May essay on orchestrating the project as a whole (triage, contributors, process) rather than the coding loop. (not read: fetch limit)
- [My AI Coding Workflow](https://refactoring.fm/p/my-ai-coding-workflow) — The original write-up of the workflow this post updates. (not read: fetch limit)
- [Updates to my AI Coding Workflow](https://refactoring.fm/p/updates-to-my-ai-coding-workflow) — The April update, the previous instalment. (not read: fetch limit)
- [Tolaria AGENTS.md](https://github.com/refactoringhq/tolaria/blob/main/AGENTS.md) — The actual agent instruction file the post describes, with TDD, quality-measurement, UI and localisation rules. (not read: fetch limit)

## Packages and tools

- [Codex](https://github.com/openai/codex) — OpenAI's coding agent, which the author switched to from Claude · area: ai-llm
- [CodeScene](https://codescene.com) — Code health and hotspot analysis used to measure the boy scout rule · area: build-tooling
- [Codacy](https://www.codacy.com) — Static analysis and code quality service used for before/after measurement · area: build-tooling
- [shadcn/ui](https://github.com/shadcn-ui/ui) — Copy-in React component collection the agent must reuse for UI · area: frontend-ui
- [Lara](https://laratranslate.com) — Translation service whose CLI extracts and translates new UI strings · area: utilities
- [Sentry](https://sentry.io) — Error monitoring, source of the crash-free rate · area: observability

## Worth learning next

- Turning AGENTS.md rules into Gates: pre-commit hooks, CI quality gates and test coverage checks that fail an agent's work automatically.
- Measuring code health trends (CodeScene-style hotspots) on an agent-written Node.js codebase.

## Source

- Issue on the web: https://refactoring.fm/p/my-ai-coding-workflow-b09
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19e8c5004026dfae)
