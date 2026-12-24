---
title: "How Notion's design team uses Claude Code to design"
source: "Lenny's Newsletter (How I AI)"
date: 2026-02-23
topic: llm-usage
tags: [claude-code, ai-prototyping, agent-skills, slash-commands, design-engineering]
link: "https://www.lennysnewsletter.com/p/this-week-on-how-i-ai-how-notions"
gmail_thread: "19c8b4243a19dc0d"
---

## Summary

Notion product designer Brian Lovin explains the shared "prototype playground" his team uses: one Next.js app where every designer's prototypes live, connected to real AI models, so Figma designs become working code through Claude Code. He says he hasn't written front-end code by hand in three months. The episode covers plan mode, custom slash commands such as `/figma`, and Claude Skills that fix recurring AI mistakes, plus his main rule for working with agents.

## Key takeaways

- "When Claude asks you to do something, teach it to do that thing itself": instead of checking the browser manually, give the agent a way to launch Chrome, test and verify.
- A skill can fix a repeated hallucination: when the model kept guessing icon names ("search" instead of "magnifying glass"), a skill that searches icon names and synonyms across the codebase removed the error.
- One shared repo for prototypes (organised by designer, with shared UI components) beats isolated setups: people discover each other's work and reuse code.
- AI experiences can't be designed in static mockups: loading states, failure modes and how a chat actually feels only show up when the prototype talks to a real model.
- A slash command can bundle a whole workflow (check MCPs are installed, pull the design, implement, verify over several iterations), which makes it usable by less technical teammates.

## Links

- [How Notion Designs with AI: Brian Lovin's Prototype Playground and Claude Code Workflows](https://www.chatprd.ai/how-i-ai/how-notion-designs-with-ai-brian-lovins-prototype-playground-and-claude-code-workflows) — Written walkthrough of the episode's workflows. (not read: fetch limit)
- [Automate Your Git and Deployment Workflow with a Custom AI Command](https://www.chatprd.ai/how-i-ai/workflows/automate-your-git-and-deployment-workflow-with-a-custom-ai-command) — A custom command that handles commit, push and deploy steps. (not read: fetch limit)
- [Build an AI Workflow to Convert Figma Designs to Code with a Self-Correction Loop](https://www.chatprd.ai/how-i-ai/workflows/build-an-ai-workflow-to-convert-figma-designs-to-code-with-a-self-correction-loop) — Figma-to-code with the agent comparing its output to the design and fixing differences. (not read: fetch limit)
- [Use Claude Code to Rapidly Build Interactive Prototypes from Ideas](https://www.chatprd.ai/how-i-ai/workflows/use-claude-code-to-rapidly-build-interactive-prototypes-from-ideas) — Going from an idea to a clickable prototype with Claude Code. (not read: fetch limit)

## Packages and tools

- [Claude Code](https://www.anthropic.com/claude-code) — Coding agent used for plan mode, slash commands and Skills in the design workflow. · area: ai-llm
- [Next.js](https://www.npmjs.com/package/next) — React framework hosting the shared prototype playground. · area: web-frameworks

## Worth learning next

- Writing Claude Code Skills and slash commands for your own backend chores (migrations, release notes, API client generation).
- Self-verification loops: give the agent a way to run and check its own output (tests, curl, browser) instead of checking by hand.

## Source

- Issue on the web: https://www.lennysnewsletter.com/p/this-week-on-how-i-ai-how-notions
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19c8b4243a19dc0d)
