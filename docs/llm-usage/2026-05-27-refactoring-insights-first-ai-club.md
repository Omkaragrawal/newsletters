---
title: "Insights from our first AI Club"
source: "Refactoring"
date: 2026-05-27
topic: llm-usage
tags: [coding-agents, agent-memory, ai-workflow, agents-md, long-running-agents]
link: "https://refactoring.fm/p/insights-from-our-first-ai-club"
gmail_thread: "19e684309f164429"
---

## Summary

Luca Rossi recaps the first monthly AI Club in the Refactoring community, where five engineering leaders shared what is working for them with AI at work. Topics: a markdown-file pattern for multi-hour agent tasks, overnight "guard" procedures for judgment calls, a daily learning rhythm, using AI on messy stakeholder tickets, and staged automation of a complex upstream merge. Paid post: the email covers the first idea fully and the second in part.

## Key takeaways

- "Combine harvester" pattern for long agent tasks: keep a markdown file holding the instructions, progress so far and next steps; the agent updates it as it goes, so anyone (or any model) can resume later instead of losing context.
- Have the agent pause after each batch, reflect on what could be done better, and rewrite the process in that file before continuing.
- Rules files (AGENTS.md / CLAUDE.md), CI and hooks catch mechanical things (coverage, static analysis, code health), but not judgment calls like "did this need an ADR?", "was a refactor missed?" or "is performance drifting?".
- For those, run daily "guards": scheduled, often overnight, agent procedures that each review the day's changes for one concern.
- The other three ideas (daily learning rhythm, stakeholder-ticket triage, staged upstream merge automation) are behind the paywall.

## Links

- [Insights from our first AI Club](https://refactoring.fm/p/insights-from-our-first-ai-club) — The full recap with all five stories (not read: paywall).

## Packages and tools

- [Tolaria](https://github.com/refactoringhq/tolaria) — The open-source project the author builds and maintains in public · area: utilities

## Worth learning next

- Write a progress-file convention (instructions, done, next) for long Claude Code tasks and test resuming across sessions.
- Set up one nightly guard, for example an agent that flags changes which should have had an architecture decision record.

## Source

- Issue on the web: https://refactoring.fm/p/insights-from-our-first-ai-club
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19e684309f164429)
