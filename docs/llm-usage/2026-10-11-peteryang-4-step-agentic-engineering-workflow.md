---
title: "The 4-Step Agentic Engineering Workflow I Use to Ship Real Apps | Micky Shimeles"
source: "Peter Yang (Behind the Craft)"
date: 2026-10-11
topic: llm-usage
tags: [coding-agents, claude-code, code-review, testing, workflow]
link: "https://creatoreconomy.so/p/agentic-engineering-workflow-ras-mic"
gmail_thread: "1a12b5f6b34352b6"
---

## Summary

Podcast episode (about 47 minutes) with full-stack engineer Micky Shimeles on a workflow that keeps coding agents from producing slop: every change has to prove itself before merge. His "software factory" is just an AGENTS.md file plus a few skills, one per step. The email covers the four steps and episode chapters; the deeper write-up is cut off (free preview only).

## Key takeaways

- Isolate: each agent works in its own git worktree, so several agents can run in parallel without stepping on each other.
- Build: a code-structure skill makes the agent follow a service-layer architecture with explicit inputs and structured return values, giving it a predictable shape to build on.
- Prove: an evidence-driven-testing skill has the agent screen-record itself exercising the app and compare before/after states for the change.
- Ship: a review loop runs an AI PR reviewer (Greptile) and iterates until the PR scores 5/5 with no unresolved comments; he usually still reviews it himself before shipping, and there is one step he never hands to agents.
- Other chapters: why he doesn't write specs, comparing Astra and Fable for coding, and whether "AI skills" are obsolete with current models.

## Links

- Episode chapters (YouTube, Apple, Spotify) and the open-source skills (new-feature, code-structure, evidence-driven-testing, greploop) are linked from the post through tracked redirects; listed by name only. (not read: from issue text)

## Packages and tools

- [Greptile](https://www.greptile.com/) — AI code reviewer used in the ship step to score PRs. · area: ai-llm
- AGENTS.md — Plain-markdown instruction file for coding agents that holds the workflow. · area: ai-llm

## Worth learning next

- Git worktrees for running parallel agent tasks on one repo.
- Turning a team's conventions (service layer, return types) into an AGENTS.md or skill that agents follow.

## Source

- Issue on the web: https://creatoreconomy.so/p/agentic-engineering-workflow-ras-mic
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a12b5f6b34352b6)
