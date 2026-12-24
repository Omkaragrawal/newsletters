---
title: "Replit Agent 4 Is Here: Plan, Design, and Build a Habit Tracking App with Multiple AI Agents"
source: "Peter Yang (Behind the Craft)"
date: 2026-03-11
topic: llm-usage
tags: [replit, coding-agents, parallel-agents, ai-app-builders, vibe-coding]
link: "https://creatoreconomy.so/p/replit-agent-4-is-here-plan-design-build-tutorial"
gmail_thread: "19cdda10f3d42400"
---

## Summary

A hands-on tutorial of Replit Agent 4, built around a small habit-tracker app. The author uses the new infinite canvas to generate four design variants at once (each by its own agent), edits the chosen design visually, then runs two build threads in parallel (calendar view and habits view) that move across a Drafts, Active, Ready board before he merges each into the main version and publishes. He also turns the post itself into a slide deck and an animation, arguing that code underlies most knowledge work.

## Key takeaways

- The working model shifts from pairing with one agent to managing several: give each thread a scoped spec, let them run, then review and merge each result yourself before it ships.
- Write per-agent prompts as small, testable specs (for example: progress rings fill at 1/3, 2/3, 3/3; editing a habit resets its streak) so parallel threads don't overlap.
- Ask for several design variants up front on the canvas and pick one, rather than iterating on a single first draft.
- Slides, animations and documents are just generated code, so a coding agent can produce many kinds of knowledge artefacts, not only apps.
- Author's market view: professional developers are a two-horse race between Claude Code and Codex; Replit targets the larger non-developer market with an integrated frontend, backend, database and security scanning stack.

## Links

- [Introducing Replit Agent 4: Built for Creativity](https://replit.com/blog/introducing-agent-4-built-for-creativity) — Replit's launch post: design and build in one place with UI variants on an infinite canvas, parallel task execution for auth, database, back end and front end that merges back into the project, and slides or other outputs in the same project; parallel runs are for Pro and Enterprise.
- Video tutorial on YouTube — The ten-minute walkthrough of the same build; the issue only links it through a tracking redirect. (not read: failed)
- Generated slide deck and animation — The two artefacts the agent produced from the post's text, hosted as Replit apps; only tracking links were in the email. (not read: failed)

## Packages and tools

- [Replit Agent 4](https://replit.com/blog/introducing-agent-4-built-for-creativity) — AI app builder with an infinite design canvas, parallel agent threads on a task board, and one-click publish · area: ai-llm
- [Claude Code](https://github.com/anthropics/claude-code) — Named by the author as one of the two leading coding agents for professional developers · area: ai-llm
- [Codex](https://github.com/openai/codex) — OpenAI's coding agent, the other half of the author's developer-tool race · area: ai-llm

## Worth learning next

- Running parallel coding agents on separate branches or worktrees and reviewing their merges, the pro-developer version of Replit's threads.
- Writing agent task specs with clear acceptance checks so their output can be reviewed quickly.

## Source

- Issue on the web: https://creatoreconomy.so/p/replit-agent-4-is-here-plan-design-build-tutorial
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19cdda10f3d42400)
