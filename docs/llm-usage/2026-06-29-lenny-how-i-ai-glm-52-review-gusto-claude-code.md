---
title: "How I AI: GLM-5.2 review & How Gusto built a new product line with Claude Code"
source: "Lenny's Newsletter (How I AI)"
date: 2026-06-29
topic: llm-usage
tags: [open-weight-models, claude-code, cursor, coding-agents, ai-native-teams]
link: "https://www.lennysnewsletter.com/p/how-i-ai-glm-52-review-and-how-gusto"
gmail_thread: "19f13f08c81aa8a5"
---

## Summary

Two How I AI episodes. In the first, Claire Vo tests GLM-5.2, Z.ai's open-weight model, inside her ChatPRD codebase through Cursor and Claude Code: a codebase audit, UI redesigns and a 45-minute autonomous bug-triage run over Sentry errors and Vercel logs. She finds it close to frontier coding quality at a fraction of the cost, with React under long agentic runs as the weak spot. In the second, Gusto co-founder and CTO Eddie Kim explains how a five-person team built Gusto Cofounder from zero code to a tier-one launch in 10 weeks with Claude Code, a permanent Zoom room and no PM, Figma, Jira or long specs, running the agent loop on Cloudflare Workers with the Vercel AI SDK.

## Key takeaways

- A 45-minute autonomous Claude Code session on GLM-5.2 (via OpenRouter) cost $3.36 for about 6 million tokens with a 72% cache hit rate, far below Opus or GPT-5.5 for similar coding work; long-context agent sessions are where open-weight pricing matters most.
- To use GLM-5.2 in Cursor: route through OpenRouter, override the OpenAI base URL to `openrouter.ai/api/v1/cursor` (the `/cursor` suffix is undocumented) and add `z-ai/glm-5.2` as a custom model; Claude Code needs two environment variables and an edit to its settings.json.
- Open weights let you switch inference providers, self-host or fine-tune without changing application code, which reduces vendor lock-in.
- GLM-5.2 is reliable for HTML and CSS but stumbled on TypeScript and React errors during long multi-step runs, so test your main stack before trusting it on critical paths; keep it in rotation beside closed models.
- Gusto's production agent was just the Vercel AI SDK on Cloudflare Workers with tools and file lookup, no agent framework: an agent is an SDK in the cloud that can read files and call tools.
- Design the team's process around AI as a primary contributor (shared context in the AI loop, minimal ceremony) instead of bolting AI onto a human-scaled workflow.

## Links

### GLM-5.2 review

- [GLM 5.2: A Live Review of an Opus-Level Open-Weights Model](https://www.chatprd.ai/how-i-ai/glm-5-2-review-open-weights-model) — Episode write-up of the GLM-5.2 tests. (not read: fetch limit)
- [How to Deploy an Autonomous AI Agent for Bug Triage and Prioritization](https://www.chatprd.ai/how-i-ai/workflows/how-to-deploy-an-autonomous-ai-agent-for-bug-triage-and-prioritization) — Walkthrough of the Sentry plus Vercel logs bug-planning run. (not read: fetch limit)
- [How to Perform an AI-Powered Codebase Audit and Architecture Visualization](https://www.chatprd.ai/how-i-ai/workflows/how-to-perform-an-ai-powered-codebase-audit-and-architecture-visualization) — Using the model to audit and map a codebase. (not read: fetch limit)
- [How to Configure the Open-Weight GLM 5.2 Model in Cursor](https://www.chatprd.ai/how-i-ai/workflows/how-to-configure-the-open-weight-glm-5-2-model-in-cursor) — The exact OpenRouter and Cursor settings. (not read: fetch limit)

### Gusto Cofounder

- [How Gusto Built a New Product Line in 10 Weeks with Claude Code, No Jira, and No Docs](https://www.chatprd.ai/how-i-ai/how-gusto-built-a-new-product-line-in-10-weeks-with-claude-code-no-jira-and-no-docs) — Episode write-up with Eddie Kim. (not read: fetch limit)
- [How to Build a New AI Product in 10 Weeks Using the 'No-Process' Method](https://www.chatprd.ai/how-i-ai/workflows/how-to-build-a-new-ai-product-in-10-weeks-using-the-no-process-method) — The team's minimal-process workflow. (not read: fetch limit)
- [How to Fix Bugs Using an AI-Powered Test-Driven Development (TDD) Workflow](https://www.chatprd.ai/how-i-ai/workflows/how-to-fix-bugs-using-an-ai-powered-test-driven-development-tdd-workflow) — Writing a failing test first and having the agent fix against it. (not read: fetch limit)

## Packages and tools

- [GLM-5.2](https://openrouter.ai/z-ai) — Z.ai's open-weight model with a 1M-token context, function calling, structured output and context caching. · area: ai-llm
- [OpenRouter](https://openrouter.ai/) — API router used to reach GLM-5.2 from Cursor and Claude Code. · area: ai-llm
- [Claude Code](https://github.com/anthropics/claude-code) — Coding agent CLI used for the long autonomous run and by Gusto's team. · area: ai-llm
- [Cursor](https://cursor.com/) — AI code editor configured with GLM-5.2 as a custom model. · area: ai-llm
- [ai](https://www.npmjs.com/package/ai) — Vercel AI SDK, the only agent layer in Gusto Cofounder. · area: ai-llm
- [Cloudflare Workers](https://workers.cloudflare.com/) — Where Gusto ran its agent loop. · area: devops-infra
- [Sentry](https://sentry.io/) — Error tracking the bug-triage agent pulled from over MCP. · area: observability

## Worth learning next

- Building a minimal agent loop with the Vercel AI SDK on Node.js (tools, file lookup, streaming).
- Prompt caching and its effect on long agent session costs.
- Evaluating open-weight models on your own codebase before swapping them in.

## Source

- Issue on the web: https://www.lennysnewsletter.com/p/how-i-ai-glm-52-review-and-how-gusto
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19f13f08c81aa8a5)
