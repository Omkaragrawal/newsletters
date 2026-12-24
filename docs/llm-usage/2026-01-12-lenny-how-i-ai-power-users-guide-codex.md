---
title: "This week on How I AI: The power user's guide to Codex"
source: "Lenny's Newsletter (How I AI)"
date: 2026-01-12
topic: llm-usage
tags: [codex, coding-agents, git-worktrees, ai-code-review, context-engineering]
link: "https://www.lennysnewsletter.com/p/this-week-on-how-i-ai-the-power-users"
gmail_thread: "19bb2f9f984364ea"
---

## Summary

The How I AI episode with Alexander Embiricos, product lead for OpenAI's Codex, on how coding agents are used inside OpenAI: milestone-based planning with a Plans.md meta-plan, parallel work with Git worktrees, and automated code review on almost every repo. It covers the internal productivity gap between Codex users and others, building the Sora Android app in 28 days, GPT-5.2, and why human judgment and context now matter more than code generation. Four step-by-step workflow write-ups accompany the episode.

## Key takeaways

- When about half of OpenAI used Codex, those users opened roughly 70% more PRs than non-users; now nearly all technical staff use it.
- Automated code review is OpenAI's most adopted Codex feature and is tuned to flag only high-confidence issues, because reviewer attention is the scarce resource.
- For big tasks, have the agent write a milestone plan first from a reusable Plans.md template (milestones, validation commands, decisions recorded), review it, then execute; this was central to shipping the Sora Android app in 28 days.
- Use `git worktree` to run several agent tasks on separate branches in separate directories of one repo, then review and merge each independently.
- Always give the agent the "why" with the "what" ("change this UI so that users do X"); context beats clever prompts.
- The harness around the model matters as much as the model, and the bottleneck is shifting to deciding what should be built.

## Links

- [3 advanced Codex workflows with OpenAI's Alex Embiricos](https://www.chatprd.ai/how-i-ai/advanced-codex-workflows-with-openai-alex-embiricos) — Overview of the episode's three workflows (Plans.md planning, parallel worktrees, exploring a new codebase) and the advice to keep reviewable artifacts.
- [How to use OpenAI Codex to understand and modify a new codebase](https://www.chatprd.ai/how-i-ai/workflows/how-to-use-openai-codex-to-understand-and-modify-a-new-codebase) — Set up Codex in VS Code, ask it how to run the project, then request behaviour changes in natural language and confirm them in the running app, with troubleshooting tips.
- [How to architect complex software projects with the Plans.md technique](https://www.chatprd.ai/how-i-ai/workflows/how-to-architect-complex-software-projects-with-openai-s-plans-md-technique) — Create a reusable Plans.md, have Codex draft an implementation plan (the example ports a TypeScript SDK to Python), iterate on it, then execute milestone by milestone with validation commands.
- [How to manage parallel development with Git worktrees and Codex](https://www.chatprd.ai/how-i-ai/workflows/how-to-manage-parallel-development-with-ai-using-git-worktrees-and-codex) — Create one worktree per task from a clean repo, run Codex CLI in each in isolation, then review and merge each branch separately.
- [Episode on YouTube](https://www.youtube.com/watch?v=xeZDHGjG5zM) — The full conversation: installing and using Codex in VS Code and the terminal, running several instances with worktrees, planning with Plans.md, and why context matters.

## Packages and tools

- [Codex](https://github.com/openai/codex) — OpenAI's coding agent (CLI, IDE extension and cloud), including automated PR review. · area: ai-llm
- [git worktree](https://git-scm.com/docs/git-worktree) — Git command for several working directories attached to one repository, used to run agent tasks in parallel. · area: cli-terminal

## Worth learning next

- Try a Plans.md-style milestone plan for one multi-day backend change and have the agent run the validation command after each milestone.
- Set up two worktrees on a Node.js service and run two agent tasks at once, then compare review effort.

## Source

- Issue on the web: https://www.lennysnewsletter.com/p/this-week-on-how-i-ai-the-power-users
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19bb2f9f984364ea)
