---
title: "What Comes After the IDE 🖥️ — with Amelia Wattenberger"
source: "Refactoring (Luca Rossi)"
date: 2026-03-20
topic: llm-usage
tags: [coding-agents, agent-orchestration, spec-driven-development, developer-tools, git-worktrees]
link: "https://refactoring.fm/p/what-comes-after-the-ide-with-amelia"
gmail_thread: "19d0a64d5a877eae"
---

## Summary

Podcast episode 59 with Amelia Wattenberger (former principal research engineer at GitHub, now at Sutter Hill Ventures and product lead at Augment Code) on Intent, Augment's workspace for orchestrating AI coding agents. Her argument is that the IDE devotes every pixel to reading code, while developers working with agents now spend more time on intent and planning, so the tool should change too. Intent's core unit is a workspace: an isolated branch and Git worktree, a set of agents, markdown notes, terminals and a spec, several of which can run at once. The free summary covers the first two agenda items; the rest (the living spec as a control plane, how AI multiplies different engineers, and changing roles) is for paid subscribers.

## Key takeaways

- Today's AI tooling mostly bolts chat onto old surfaces (IDE, CLI, GitHub); a tool designed around agents should be organised around tasks and intent, not files.
- Give each task its own workspace (branch plus Git worktree, agents, notes, terminals, spec) so you can run several in parallel without juggling branches or hunting through old chats.
- Split agents into focused roles: a coordinator delegates to implementers and verifiers, with defaults adjustable in natural language.
- A spec kept alive alongside the work acts as the control plane for agents (the episode's third topic, paywalled).

## Links

- [Intent by Augment Code](https://www.augmentcode.com/intent) — Product page for the agent-orchestration workspace discussed in the episode. (not read: fetch limit)
- [Intent: a workspace for agent orchestration (Augment blog)](https://augmentcode.com/blog/intent-a-workspace-for-agent-orchestration) — Augment's launch post on Intent's workspace and coordinator/implementer/verifier design. (not read: fetch limit)
- [What Comes After the IDE (Refactoring)](https://refactoring.fm/p/what-comes-after-the-ide-with-amelia) — The episode page with YouTube, Apple and Spotify players; the written summary past section 2 is paid-only. (not read: paywall)

## Packages and tools

- [Intent](https://www.augmentcode.com/intent) — Augment Code's workspace for running multiple coding agents per task with specs, notes and worktrees · area: ai-llm

## Worth learning next

- Try one task per Git worktree with a separate agent each, and see how it changes review and merge flow.
- Set up a coordinator/implementer/verifier split in your own agent setup and compare defect rates against a single agent.

## Source

- Issue on the web: https://refactoring.fm/p/what-comes-after-the-ide-with-amelia
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19d0a64d5a877eae)
