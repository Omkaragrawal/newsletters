---
title: "Salesforce is Going All-In on AI, Neglecting User Interfaces"
source: "Engineering Leadership"
date: 2026-04-27
topic: llm-usage
tags: [ai-agents, mcp, ai-adoption, code-quality, ai-workflow, agent-evals]
link: "https://newsletter.eng-leadership.com/p/salesforce-is-going-all-in-on-ai"
gmail_thread: "19dce700c0137613"
---

## Summary

Gregor Ojstersek's recap of Salesforce's TDX 2026 conference and his talks with Salesforce product and research leaders. Salesforce is betting that enterprise software will be driven by agents rather than people clicking through screens: Headless 360 exposes the platform as APIs, MCP tools and CLI commands, and Agentforce gets an open-sourced Agent Script language and Claude Code skills for an agent development lifecycle. Salesforce AI Research names three trends: simulation environments with synthetic data, ambient (proactive) intelligence and agent-to-agent communication. The last part shows how Salesforce engineers use AI for prototyping, planning, code quality and production observability.

## Key takeaways

- Salesforce's bet is "headless": every capability as an API, MCP tool or CLI command so agents can act without a UI; ask whether your own product's moat is its UI or its automation surface.
- Start agent work with simulation: test agents in safe environments on synthetic data across scenarios (text, voice) before real traffic; this is where evals live.
- Agent-to-agent communication is still weak: a study of an agent-only social network (about 800k posts and 3.5M comments) found fluent text with little real substance.
- Salesforce's "deep planning" CLI interviews you about requirements and checks for reusable APIs and code before any code is written: plan, reuse, then build only what is needed.
- Code Analyzer runs about 700 rules (ESLint plus Apex checks plus custom API-call analysis) while coding, on PR open and in CI; AI makes the platform's 80% test-coverage rule easier to meet.
- Production observability (Scale Center, ApexGuru) feeds insights into the IDE and can find a root cause, explain it, suggest a fix and open a PR.

## Links

- [Salesforce Headless 360 announcement](https://www.salesforce.com/news/stories/salesforce-headless-360-announcement/) — Salesforce's launch post saying everything on the platform is now an API, MCP tool or CLI command that agents can use. (not read: fetch limit)
- [Agent Script language reference](https://developer.salesforce.com/docs/ai/agentforce/references/agent-script/agent-script-reference.html) — Docs for the open-sourced language that defines how Agentforce agents reason and what they are responsible for. (not read: fetch limit)
- [The agent development lifecycle, headless](https://www.salesforce.com/blog/agent-development-lifecycle-headless/) — Salesforce's post on building, deploying, testing and monitoring Agentforce agents from coding tools, including Claude Code skills. (not read: fetch limit)
- [TDX 2026 live blog](https://www.salesforce.com/news/stories/tdx-2026-live-blog/) — Salesforce's running coverage of the conference announcements. (not read: fetch limit)
- [Salesforce Code Analyzer](https://developer.salesforce.com/docs/platform/salesforce-code-analyzer/guide/code-analyzer.html) — Static analysis that combines ESLint, PMD-style Apex rules and Salesforce's own engines, usable in the IDE, on PRs and in CI. (not read: fetch limit)
- [ApexGuru engine](https://developer.salesforce.com/docs/platform/salesforce-code-analyzer/guide/engine-apexguru.html) — AI-based analysis of how Apex code behaves at runtime, pointing out performance problems and fixes. (not read: fetch limit)

## Packages and tools

- [Agentforce](https://www.salesforce.com/agentforce/) — Salesforce's platform for building AI agents · area: ai-llm
- [Agent Script](https://developer.salesforce.com/docs/ai/agentforce/guide/ascript-lang.html) — Salesforce's agent-definition language, now open source with spec, grammar, parser and compiler · area: ai-llm
- [Agentforce Vibes](https://www.salesforce.com/news/stories/tdx-2026-live-blog/apply-agentforce-vibes/) — Salesforce's Copilot-like coding assistant (VS Code extension and browser IDE), v2.0 with plan and agent modes · area: ai-llm
- [Salesforce Code Analyzer](https://developer.salesforce.com/docs/platform/salesforce-code-analyzer/guide/code-analyzer.html) — Rule-based code quality scanning with about 700 rules · area: build-tooling
- [ApexGuru](https://developer.salesforce.com/docs/platform/salesforce-code-analyzer/guide/engine-apexguru.html) — Runtime-aware Apex performance insights inside Scale Center · area: observability
- [ESLint](https://www.npmjs.com/package/eslint) — JavaScript linter used inside Code Analyzer · area: build-tooling
- [Claude Code](https://www.anthropic.com/claude-code) — Coding agent; Salesforce ships ADLC skills for it · area: ai-llm
- [Cursor](https://cursor.com/) — AI code editor the author prefers for general building · area: ai-llm

## Worth learning next

- Exposing a backend's capabilities as an MCP server alongside its REST API, so agents can use it directly.
- Building a simulation and synthetic-data harness to evaluate an agent before it sees production traffic.
- Running the same static-analysis rule set at three points (editor, PR, CI) in a Node.js monorepo.

## Source

- Issue on the web: https://newsletter.eng-leadership.com/p/salesforce-is-going-all-in-on-ai
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19dce700c0137613)
