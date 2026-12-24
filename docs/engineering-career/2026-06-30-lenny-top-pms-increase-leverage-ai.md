---
title: "How top PMs increase their leverage with AI"
source: "Lenny's Newsletter"
date: 2026-06-30
topic: engineering-career
tags: [ai-pm, ai-productivity, mcp, ai-prototyping, product-management]
link: "https://www.lennysnewsletter.com/p/how-top-pms-increase-their-leverage"
gmail_thread: "19f18bfaa1746cc5"
---

## Summary

A guest post by Colin Matthews, who has trained over 30,000 PMs on AI, launching a course he co-developed with Lenny (the course promo is left out). He describes three "ladders of leverage" for working with AI: personal (getting your own to-dos done), product (closing the gap between idea and shipped code) and systems (repeatable workflows that hand work to AI with good results). Each ladder has three rungs, from AI assisting you, to AI doing a task you review, to AI completing multi-step work and checking itself. The email covers the personal and product ladders in detail; the systems ladder is cut off for paid readers.

## Key takeaways

- The top rung of personal leverage is connecting your LLM to your tools over MCP (analytics, docs, design) so it completes a whole task, such as a 30-day retention cohort comparison pulled from PostHog, and asking it to cite sources so you can verify.
- Once a workflow gives a good result, lock it in by asking the model to turn that same chat into a skill, so the next run starts from your standards.
- Prototype on the real codebase, not a web prototyping tool: have an engineer generate a UI-only repo with all components, styles and routes plus a local mock data store mirroring the API model, runnable with no env vars or backend.
- Agent-made PRs from PMs fit copy changes, small UI tweaks and views over existing backend APIs; anything needing new infrastructure belongs with engineers.
- Not every task needs the top rung; pick the level of AI that fits the work in front of you.
- Executives are moving from expecting AI for prototyping and general productivity to expecting it to complete whole tasks.

## Links

- Become an AI-Native Builder course — The course the post launches; promo, not summarised. (not read: failed)
- Connector directories for Claude, ChatGPT and Gemini — Where to add MCP connections to tools like Figma, Amplitude, PostHog and Pendo; the email links are tracking redirects. (not read: failed)

## Packages and tools

- [Claude Code](https://github.com/anthropics/claude-code) — Coding agent used to prototype on the real codebase and open PRs. · area: ai-llm
- [Codex](https://github.com/openai/codex) — OpenAI's coding agent, an alternative for codebase-based prototypes. · area: ai-llm
- [Cursor](https://cursor.com/) — AI editor that can connect to MCP tools. · area: ai-llm
- [PostHog](https://github.com/PostHog/posthog) — Product analytics queried over MCP for the retention analysis example. · area: observability
- [Lovable](https://lovable.dev/) — Web AI prototyping tool for quick concept mocks. · area: frontend-ui
- [Replit](https://replit.com/) — Browser-based AI app builder used for throwaway prototypes. · area: frontend-ui
- [Magic Patterns](https://www.magicpatterns.com/) — AI prototyping tool for UI mocks. · area: frontend-ui

## Worth learning next

- Setting up a UI-only repo with a mock data layer so non-engineers can prototype safely against real components.
- Writing agent skills that capture a team's standards for recurring tasks.
- As a team lead, defining which PR types non-engineers may ship with agents.

## Source

- Issue on the web: https://www.lennysnewsletter.com/p/how-top-pms-increase-their-leverage
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19f18bfaa1746cc5)
