---
title: "Claude Code + Analytics = Vibe PMing"
source: "Product Growth (Aakash Gupta)"
date: 2026-02-25
topic: engineering-career
tags: [ai-pm, claude-code, mcp, agent-skills, context-management, product-analytics]
link: "https://www.news.aakashg.com/p/frank-lee-podcast"
gmail_thread: "19c9228edcad2b2d"
---

## Summary

A podcast episode and written guide with a principal AI PM at Amplitude on "vibe PMing": connecting Claude Code to analytics, ticketing and feedback tools through MCP so an agent pulls data, explains metric moves, synthesises feedback, drafts specs and files tickets. The guide covers setup (a Markdown product repo, MCP servers, skills, context hygiene), five concrete workflows, the two most common MCP mistakes, and habits for becoming an AI-native PM.

## Key takeaways

- MCP only connects an agent to data and actions; it does not orchestrate multi-step work by itself, so the repeatable value comes from skills (a Markdown file with a name, when to use it, and execution heuristics) invoked like `/analyze-chart`.
- Tool names, descriptions and instructions of an MCP server are all sent to the model as context: clearer names mean fewer wrong tool calls, so tune the descriptor when you find an edge case, much like eval-driven development.
- Keep only the MCP servers you need active; each loaded server adds tool descriptions to every query, slowing responses and adding noise (clients with dynamic tool loading reduce this).
- At about 80-90% context use, don't wait for auto-compaction: have the agent write a Markdown progress summary, then start a fresh session from that file.
- Keep PRDs, plans and templates as Markdown in a repo and reference them with `@`, so the agent drafts specs in your own template instead of from scratch.
- Example workflows: chart anomaly analysis in ~90 seconds (data, related events, feature-flag changes, feedback cross-reference), a weekly dashboard digest to Slack, clustered feedback reports, insight-to-PRD drafting, and routing small fixes straight to a coding agent or filing a Linear ticket via MCP.

## Links

- [Context engineering](https://www.news.aakashg.com/p/context-engineering) — Linked as the explainer for MCP and how to feed agents the right context. (not read: fetch limit)
- [How to use Claude Code like a pro](https://www.news.aakashg.com/p/how-to-use-claude-code-like-a-pro) — Weekly AI update on Claude Code v2.1 features plus news; mostly for paid subscribers.
- [The product analytics market overview](https://www.news.aakashg.com/p/the-product-analytics-market-overview) — Deep dive on the product analytics market built from vendor and buyer interviews, with a scored vendor quadrant that rates Amplitude highest; the deployment section is paywalled.
- [How Cursor grows](https://www.news.aakashg.com/p/how-cursor-grows) — Growth profile of Cursor, which hit about $500M ARR roughly 30 months after launch with ~100 people; the growth-engine analysis is paywalled. (not read: paywall)
- [Product requirements documents](https://www.news.aakashg.com/p/product-requirements-documents-prds) — History of the PRD and a structured approach with examples, common mistakes and best practices.
- [How Linear grows](https://www.news.aakashg.com/p/how-linear-grows) — Deep dive on Linear's growth; free part covers its history, 18,000+ paying customers and profitability since 2021. (not read: paywall)
- [Steal 6 of my Claude skills](https://www.news.aakashg.com/p/steal-6-of-my-claude-skills) — Six reusable skills: LinkedIn post writer, prompt engineer, agent workflow, idea validator, PRD writer and product designer.
- [Ralph Wiggum for Claude Code](https://www.news.aakashg.com/p/ralph-wiggum-for-claude-code) — Linked from the context-window tip; a guide to a Claude Code technique from the same newsletter. (not read: fetch limit)
- [AI customer intelligence](https://www.news.aakashg.com/p/ai-customer-intelligence) — Linked for AI feedback synthesis; covers piping scattered customer feedback into one place for analysis. (not read: fetch limit)
- [AI product strategy](https://www.news.aakashg.com/p/ai-product-strategy) — Four traps of AI strategy ("sprinkle some AI on it" among them) and the alternative: start with a real user problem, treat proprietary data as the moat, design for human-AI collaboration. Framework paywalled. (not read: paywall)
- [AI evals explained simply](https://www.news.aakashg.com/p/ai-evals-explained-simply) — Earlier episode on evals from first principles, linked for eval-driven development. (not read: fetch limit)
- [AI PM learning roadmap](https://www.news.aakashg.com/p/ai-pm-learning-roadmap) — Linked for staying current with weekly model and agent releases. (not read: fetch limit)
- [AI PM observability](https://www.news.aakashg.com/p/ai-pm-observability) — Linked for pulling data from traces; on why tracing matters beside evals. (not read: fetch limit)
- [AI prototyping tutorial](https://www.news.aakashg.com/p/ai-prototyping-tutorial) — Compares v0, Bolt, Replit and Lovable and when each fits; the step-by-step tutorials are paid. (not read: paywall)
- [PM OS](https://www.news.aakashg.com/p/pm-os) — The author's PM operating system in Claude Code, linked for tools like Granola and Wispr Flow. (not read: fetch limit)
- [Full transcript](https://www.aakashg.com/mastering-analytics-and-claude-code-the-complete-aipm-workflow-with-frank-lee/) — Complete transcript of the episode. (not read: fetch limit)

### Related content

- [The AI stack for PMs](https://www.news.aakashg.com/p/ai-stack-pm) — Earlier guide to the AI tools a PM should use. (not read: fetch limit)
- [Practical AI agents for PMs](https://www.news.aakashg.com/p/practical-ai-agents-pms) — Earlier guide on agents a PM can actually use. (not read: fetch limit)
- [How to build an AI-native PM operating system with Mike Bal](https://www.news.aakashg.com/p/mike-bal-podcast) — Earlier episode on building a PM operating system around AI tools. (not read: fetch limit)
- [Advanced guide to AI prototyping with Sachin Rekhi](https://www.news.aakashg.com/p/sachin-rekhi-podcast) — Earlier episode on advanced AI prototyping. (not read: fetch limit)

## Packages and tools

- [Claude Code](https://github.com/anthropics/claude-code) — Terminal coding agent used here as a PM workbench with MCP servers and skills. · area: ai-llm
- [Amplitude MCP](https://amplitude.com/docs/amplitude-ai/amplitude-mcp) — MCP server exposing Amplitude charts, dashboards, feedback, experiments and feature flags to agents. · area: ai-llm
- [Linear](https://linear.app) — Issue tracker whose MCP server lets the agent file and assign tickets. · area: devops-infra
- [Cursor](https://cursor.com) — AI code editor, an alternative workbench for the same workflows. · area: ai-llm
- [Granola](https://www.granola.ai) — AI meeting notes tool in the author's stack. · area: ai-llm
- [Wispr Flow](https://wisprflow.ai) — Voice dictation tool in the author's stack. · area: utilities

## Worth learning next

- Write two or three Claude Code skills for your own backend chores (log triage, incident summary, PR description) and compare them with ad hoc prompts.
- Design MCP tool names and descriptions for a service you own, and test how often the model picks the wrong tool.

## Source

- Issue on the web: https://www.news.aakashg.com/p/frank-lee-podcast
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19c9228edcad2b2d)
