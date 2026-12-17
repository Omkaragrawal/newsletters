---
title: "How I AI: GPT-6.3 Astra review + How Metaview hit 90% AI adoption company-wide"
source: "Lenny's Newsletter (How I AI)"
date: 2026-12-14
topic: llm-usage
tags: [coding-agents, long-running-agents, ai-adoption, mcp, agent-costs]
link: "https://www.lennysnewsletter.com/p/how-i-ai-gpt-63-astra-review-how"
gmail_thread: "1a2754d21ad514dd"
---

## Summary

Two podcast episodes. Claire Vo spends 72 hours with GPT-6.3 Astra and Codex Persistent Mode: overnight code cleanups with dozens of subagents, browser-based QA on preview deploys, and creative 3D work. Nick Mayhew explains how Metaview went from under 20% to about 90% weekly AI adoption, with ops and finance building an analytics warehouse through Claude Code and an MCP connector, and an internal Slack coding agent that has merged 1,600+ PRs.

## Key takeaways

- Long-horizon agents can pay down prototype debt: in one overnight Persistent Mode run, 70 subagents removed 117,000 lines, added 64,000, centralised duplicated logic and kept 8,000 tests green (about 250,000 lines removed across three products).
- Give an agent a preview URL and ask it to test the user paths touched by a change, then report paths tested, bugs with repro steps and what it couldn't verify; a human reviews before merge. One such run spent about two hours and caught bugs before a large merge.
- Turn Persistent Mode off for simple requests (it badly overworks them), and use side chats in long threads to ask questions without losing context to compaction.
- Trust the model to execute a well-defined spec, not to decide what to build: strong engineer, weak product strategist.
- Measure what people do with AI, not license counts: Metaview tracks usage by person, department and tool, and replaced a fragile master spreadsheet with a database behind an MCP connector that anyone can query.
- Expect 2027 to be about agent cost control: adopt frontier models, see the bill, then route simple steps to cheaper models and decide who controls model choice and spend caps.

## Links

- [Automate front-end QA testing for a preview deployment using an AI agent](https://www.chatprd.ai/how-i-ai/workflows/automate-front-end-qa-testing-for-a-preview-deployment-using-an-ai-agent) — Deploy to a preview URL, have Codex (ideally Persistent Mode) browse and test the affected user paths, and get a report of paths, bugs with repro steps and gaps for a human to review before merging.
- [Create interactive, painterly animations using AI and Blender](https://www.chatprd.ai/how-i-ai/workflows/create-interactive-painterly-animations-using-ai-and-blender) — Building stylised 3D scenes in code with Blender Grease Pencil and a custom CPU renderer, then saving the style as a reusable skill. (not read: from issue text)
- [Query your company's AI adoption data using a custom Claude connector](https://www.chatprd.ai/how-i-ai/workflows/query-your-company-s-ai-adoption-data-using-a-custom-claude-connector) — A custom MCP connector over the company analytics database, with skill files describing the schema; users ask plain-language questions about adoption by department and tool and chart trends.
- [Use a Slack agent for automated meeting preparation](https://www.chatprd.ai/how-i-ai/workflows/use-a-slack-agent-for-automated-meeting-preparation) — Metaview's internal Slack agent preparing meeting briefs. (not read: from issue text)

## Packages and tools

- [Codex](https://openai.com/codex/) — OpenAI's coding agent; Persistent Mode gives it multi-hour or overnight runs. · area: ai-llm
- [Claude Code](https://www.npmjs.com/package/@anthropic-ai/claude-code) — Anthropic's coding agent, used by Metaview's non-engineers to build an analytics warehouse. · area: ai-llm
- [Model Context Protocol](https://modelcontextprotocol.io/) — Protocol for connecting models to tools and data; used for the adoption-analytics connector. · area: ai-llm
- [Blender](https://www.blender.org/) — 3D suite whose Grease Pencil was driven from code for painterly animations. · area: utilities

## Worth learning next

- Wire an agent QA pass into your preview-deploy pipeline and compare what it catches with your e2e tests.
- Per-step model routing and cost-per-task tracking for coding agents.

## Source

- Issue on the web: https://www.lennysnewsletter.com/p/how-i-ai-gpt-63-astra-review-how
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a2754d21ad514dd)
