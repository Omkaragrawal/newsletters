---
title: "How I AI: HTML is the new Markdown: How Anthropic engineers are building with Claude Code"
source: "Lenny's Newsletter (How I AI)"
date: 2026-05-18
topic: llm-usage
tags: [claude-code, spec-driven-development, ai-workflows, prompting, context-engineering]
link: "https://www.lennysnewsletter.com/p/how-i-ai-html-is-the-new-markdown"
gmail_thread: "19e3ba0a95078f59"
---

## Summary

How I AI episode with Thariq Shihipar from Anthropic's Claude Code team, recorded live at Code with Claude. He shows how he uses HTML artifacts instead of Markdown to plan projects, write interactive specs, build throwaway micro-apps for editing parts of a plan, and keep a living design system, so humans stay engaged as agents do more of the work. He describes engineers as "compute allocators", says only about 1% of the tokens he generates reach production code, and argues verification is replacing classic unit testing. Companion ChatPRD write-ups walk through three of the workflows step by step.

## Key takeaways

- Ask the agent for plans as HTML, not thousand-line Markdown: interactive sections, mockups and visuals make you actually read and critique the plan instead of skimming it, which keeps you in the loop.
- Treat yourself as a compute allocator: when an agent can run eight hours (about $500 of compute) on a task, the key skill is deciding what's worth building and fixing boundaries in the spec and planning phase.
- Simple, trusting prompts beat over-constrained ones: "Create an HTML file with a plan. Help me visualize. Include excerpts, mockups, code, whatever is needed to give me maximum context."
- Build disposable micro-UIs for one job, such as an editor for one rules table in your plan, then throw them away; cheap tokens make bespoke tools worth it.
- Keep a living design system as one HTML file (colours, type, spacing, components) that any project or agent can read; Claude can also extract one from an existing codebase.
- Verification is not the same as testing: rubrics, managed agents checking outcomes and recorded videos of what the agent did are taking over part of the unit tests' job.

## Links

- [How I AI: Thariq Shihipar on replacing Markdown with HTML for AI-powered development](https://www.chatprd.ai/how-i-ai/claude-code-anthropic-thariq-shihipar-on-replacing-markdown-with-html) — ChatPRD's written recap of the episode and its workflows. (not read: fetch limit)
- [Generate a living HTML design system with AI for UI consistency](https://www.chatprd.ai/how-i-ai/workflows/generate-a-living-html-design-system-with-ai-for-ui-consistency) — Step-by-step: have Claude extract and encode a design system as a single HTML file reused across projects. (not read: fetch limit)
- [Build disposable micro-apps with AI to edit complex plans](https://www.chatprd.ai/how-i-ai/workflows/build-disposable-micro-apps-with-ai-to-edit-complex-plans) — Step-by-step: generate a purpose-built UI to edit one section of a plan, then discard it. (not read: fetch limit)
- [Create interactive HTML project plans with AI for better visualization](https://www.chatprd.ai/how-i-ai/workflows/create-interactive-html-project-plans-with-ai-for-better-visualization) — Step-by-step: prompt for an HTML plan with excerpts, mockups and code for maximum context. (not read: fetch limit)

## Packages and tools

- [Claude Code](https://www.npmjs.com/package/@anthropic-ai/claude-code) — Anthropic's terminal coding agent, used here to produce HTML plans, specs and micro-apps. · area: ai-llm
- [ChatPRD](https://www.chatprd.ai/) — AI tool for product docs that publishes the How I AI workflow write-ups. · area: ai-llm

## Worth learning next

- Next time you plan a Node.js feature with an agent, ask for the plan as a single interactive HTML page and compare how closely you review it.
- Explore verification rubrics and agent-run checks as a complement to unit tests for AI-written code.

## Source

- Issue on the web: https://www.lennysnewsletter.com/p/how-i-ai-html-is-the-new-markdown
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19e3ba0a95078f59)
