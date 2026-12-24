---
title: "How to Build a Full AI Dev Team in Claude Code | Guide from Google PM Gabor Meyer"
source: "Product Growth (Aakash Gupta)"
date: 2026-05-01
topic: llm-usage
tags: [claude-code, multi-agent, spec-driven-development, context-engineering, code-quality]
link: "https://www.news.aakashg.com/p/claude-code-dev-team"
gmail_thread: "19de0997cc7cdd3d"
---

## Summary

A podcast episode and written guide with Gabor Mayer, a Google PM who has not written production code in 15 years but ships App Store apps using 21 specialised Claude Code agents. It explains why one-prompt vibe coding breaks after the prototype (context compression drops details, unmaintainable code, no dependency order), then walks through his architecture: a System Analyst agent that interrogates requirements and writes Confluence docs and Jira tickets, a "Spaghetti Agent" for code quality, a UX Flow Architect for Figma prototypes, a CTO agent and others. The workflow is spec first (dictated in the Claude app), then design via Figma Make and the Figma MCP, ticket review by the whole agent team, and sprint-by-sprint builds, about 72 minutes from idea to App Store submission in the demo.

## Key takeaways

- Context compression fails silently: given one huge spec, the agent kept the layout but dropped the whole colour palette, because styling ranks below functional logic when the window is full. Give each agent only the context its job needs (brand guide to the designer, architecture to the CTO agent).
- Make a requirements agent ask clarifying questions "one at a time" and forbid it from writing documentation until all are answered; in the demo it asked 14 questions (vector DB, usage limits, history handling, fallback, iOS version, naming) before writing anything.
- Prime a role by first asking the model what separates a good system analyst from a bad one, then tell it to act as the good one.
- Run a dedicated code-quality agent after every sprint (naming, circular references, comments, structural debt), since generated code that compiles is not the same as maintainable code.
- Order work by dependency: database in sprint 1, API in sprint 2, front end in sprint 3, integration in sprint 4; the Atlassian MCP cannot create Jira sprints, so tags stand in for them.
- Have the whole agent team review every ticket before coding (designer checks screenshots, test architect checks coverage, CTO checks architecture).
- Encode lessons into reusable agent markdown files so each project starts stronger; start with three agents and add roles when you hit friction.
- Cost note: on the $200 Max plan a major build session used about 10% of the monthly allowance, so roughly ten full builds a month.

## Links

- [How to Build a Full AI Dev Team in Claude Code](https://www.news.aakashg.com/p/claude-code-dev-team) — The full guide and 135-minute episode, with the one-page 10-step playbook and links to Gabor's shared agent resources.

## Packages and tools

- [Claude Code](https://docs.anthropic.com/en/docs/claude-code) — Anthropic's coding agent; custom agents are defined as markdown files. · area: ai-llm
- [Figma MCP server](https://www.figma.com/) — Lets Claude Code create and read Figma screens; colours were lost when the spec was bundled with styling. · area: ai-llm
- [Figma Make](https://www.figma.com/make/) — Generates a brand guideline from inspiration screenshots. · area: frontend-ui
- [Atlassian MCP](https://www.atlassian.com/) — Connects agents to Jira and Confluence; cannot create sprints, so tags are used. · area: ai-llm
- [Chrome DevTools MCP](https://github.com/ChromeDevTools/chrome-devtools-mcp) — Lets the agent check rendered designs in a real browser. · area: testing
- [superwhisper](https://superwhisper.com/) — Voice dictation used to dictate long specs quickly. · area: utilities
- [Flutter](https://flutter.dev/) — Mobile framework used for the demo app. · area: frontend-ui
- [Firebase](https://firebase.google.com/) — Backend for the demo app, with Secret Manager for API keys. · area: devops-infra
- [Vertex AI](https://cloud.google.com/vertex-ai) — Embeddings for the rulebook vector search in the demo app. · area: ai-llm

## Worth learning next

- Spec-first prompting for your own Node.js services: a requirements interview step before any code generation.
- Splitting context across sub-agents in Claude Code and measuring what gets dropped.
- Automated code-quality checks (lint rules, dependency-cycle detection) to run after each AI-generated change.

## Source

- Issue on the web: https://www.news.aakashg.com/p/claude-code-dev-team
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19de0997cc7cdd3d)
