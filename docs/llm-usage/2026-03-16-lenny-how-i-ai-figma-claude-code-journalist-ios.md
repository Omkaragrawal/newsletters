---
title: "This week on How I AI: From Figma to Claude Code and back & From journalist to iOS developer"
source: "Lenny's Newsletter (How I AI)"
date: 2026-03-16
topic: llm-usage
tags: [claude-code, mcp, agent-skills, ai-code-review, ai-workflow]
link: "https://www.lennysnewsletter.com/p/this-week-on-how-i-ai-from-figma"
gmail_thread: "19cf730438869110"
---

## Summary

Two How I AI episodes. In the first, a designer and an engineer from Figma show a continuous design-to-code loop: pull a live UI from production, staging or localhost into Figma as editable frames, explore variations, and push changes back to code with Claude Code and MCP servers; the engineer also turns team SOPs into Claude Code skills. In the second, LinkedIn's editor in chief explains how he ships iOS apps without writing code, using a two-agent builder/reviewer setup in Claude Code, a feature tracker with AI prioritisation, and a daily "what did I drop the ball on?" check with Copilot.

## Key takeaways

- Turn engineering wiki checklists into executable skills: a `/ship` skill runs pre-flight checks, pushes to Git, watches CI and fixes minor lint failures, retrying up to five times within a one-hour timeout.
- Pair a builder agent with a separate reviewer agent that critiques for security and architecture; the hand-off between them adds checks and balances and helps the human learn the code.
- Spend real time making the codebase legible to AI (the Figma engineer spends 20% to 30% of his time on structure) so each prompt achieves more.
- Use MCP to pull the real production state into design tools so designs never drift from what shipped; direct manipulation still beats prompting for precise tweaks like exact colours.
- Log every agent session to Markdown files ("write it into a file, log everything") to work around context limits and your own memory when returning to a project.
- Keep a running feature backlog in a chat with an instruction to estimate build time and score impact (1 to 3) on customer happiness and growth, so you always have a prioritised next task.

## Links

### From Figma to Claude Code and back

- [How Figma's team syncs design and code with Claude Code and Codex](https://www.chatprd.ai/how-i-ai/how-figma-team-syncs-design-and-code-with-claude-code-and-codex) — Episode write-up of the round-trip design and code workflow. (not read: fetch limit)
- [Automate your pre-merge PR checklist with a custom AI /ship skill](https://www.chatprd.ai/how-i-ai/workflows/automate-your-pre-merge-pr-checklist-with-a-custom-ai-ship-skill) — Step-by-step build of the `/ship` skill that runs checks, pushes and babysits CI. (not read: fetch limit)
- [Automate design documentation by exporting all component states from code to Figma](https://www.chatprd.ai/how-i-ai/workflows/automate-design-documentation-by-exporting-all-component-states-from-code-to-figma) — Generating Figma documentation of every component state straight from code. (not read: fetch limit)
- [Create a bidirectional sync between production code and Figma designs with AI](https://www.chatprd.ai/how-i-ai/workflows/create-a-bidirectional-sync-between-production-code-and-figma-designs-with-ai) — Keeping Figma and production in sync in both directions via MCP. (not read: fetch limit)

### From journalist to iOS developer

- [Daniel Roth's dueling agent workflow for building iOS apps](https://www.chatprd.ai/how-i-ai/daniel-roth-dueling-agent-workflow-for-building-ios-apps) — Episode write-up of the builder/reviewer agent setup. (not read: fetch limit)
- [Build iOS apps with a dueling AI agent workflow](https://www.chatprd.ai/how-i-ai/workflows/build-ios-apps-with-a-dueling-ai-agent-workflow) — Walkthrough of planning, branching and shipping with two agents. (not read: fetch limit)
- [How to use Claude for AI-powered feature prioritization](https://www.chatprd.ai/how-i-ai/workflows/how-to-use-claude-for-ai-powered-feature-prioritization) — The feature-tracker prompt with time estimates and impact scores. (not read: fetch limit)
- [How to use a simple Copilot prompt to never drop the ball again](https://www.chatprd.ai/how-i-ai/workflows/how-to-use-a-simple-copilot-prompt-to-never-drop-the-ball-again) — The end-of-day prompt that scans mail, chat and docs for unanswered items. (not read: fetch limit)

## Packages and tools

- [Claude Code](https://www.anthropic.com/claude-code) — Anthropic's coding agent, used for skills and the builder/reviewer setup. · area: ai-llm
- [Figma MCP server](https://www.figma.com/) — Lets agents read and write Figma designs, used for the design-code sync. · area: ai-llm
- [Microsoft Copilot](https://copilot.microsoft.com/) — Used for the daily "what did I drop" check across mail and Teams. · area: ai-llm

## Worth learning next

- Writing a `/ship`-style Claude Code skill for a Node.js service: lint, test, push, watch CI, fix trivial failures.
- Setting up a reviewer sub-agent with a security and architecture checklist for your own PRs.

## Source

- Issue on the web: https://www.lennysnewsletter.com/p/this-week-on-how-i-ai-from-figma
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19cf730438869110)
