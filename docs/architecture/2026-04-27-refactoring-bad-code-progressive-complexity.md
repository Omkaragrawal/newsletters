---
title: "Bad code, progressive complexity, and weekly readings"
source: "Refactoring"
date: 2026-04-27
topic: architecture
tags: [tech-debt, code-quality, ai-coding, api-design, claude-md]
link: "https://refactoring.fm/p/bad-code-progressive-complexity-and"
gmail_thread: "19dcdc1a93c50fca"
---

## Summary

A Monday Ideas edition from Luca Rossi. It opens with a sponsored recap of Salesforce TDX (Agentforce, Headless 360's MCP tools, the open-sourced Agent Script language). The main idea splits tech debt into "bad code" (missing tests, high complexity, coupling, duplication, stale libraries) and "misaligned code" (clean code that no longer fits where the product is heading). Luca argues the first kind is now mostly avoidable with AI agents plus enforced quality gates, while the second still needs human review of architecture and abstractions. It also revisits Guillermo Rauch's "progressive disclosure of complexity" and lists three weekly readings on AI-driven engineering.

## Key takeaways

- Split tech debt into bad code and misaligned code: quality gates can stop the first, but only human design review catches abstractions that no longer match product intent.
- On Tolaria (100K+ lines, 3K+ tests, 70+ ADRs, all AI-written) AI code must pass three gates: high test coverage, strong CodeScene health scores and current library/docs usage.
- Put those rules in both CLAUDE.md and CI, because agents forget or ignore instructions; CI is what makes the basics trustworthy without reading every line.
- Progressive disclosure of complexity: a great platform needs only a few lines to start, adds complexity only when a requirement demands it, and uses the same technology at every scale.
- LLMs lack the programmer's "laziness" that drives abstraction, so you must supply that constraint or the codebase loses elegance and maintainability.

## Links

- [Salesforce Headless: all agents, all access (Conor Bronsdon)](https://dev.to/conor_61d358cde152bb5800a/salesforce-headless-all-agents-all-access-19ka) — The guest write-up of TDX: Agentforce as Salesforce's fastest-growing product, 60+ MCP tools in Headless 360, Agent Script open-sourced with its full spec and compiler, Agentforce Vibes 2.0 and new Slack agents. (not read: fetch limit)
- [How I run the Tolaria project](https://refactoring.fm/p/how-i-run-the-tolaria-project) — Luca's notes on Tolaria, his open-source app that grew past 6,000 GitHub stars in a week and whose code was written entirely by AI agents. (not read: fetch limit)
- [My AI Coding Workflow](https://refactoring.fm/p/my-ai-coding-workflow) — Feb 2026 article describing Luca's agent-driven development setup and the guardrails around it. (not read: fetch limit)
- [Updates to My AI Coding Workflow](https://refactoring.fm/p/updates-to-my-ai-coding-workflow) — April 2026 follow-up with what changed in that workflow. (not read: fetch limit)
- [The Vercel journey with Guillermo Rauch](https://refactoring.fm/p/the-vercel-journey-with-guillermo) — The 2025 podcast interview where Rauch explains progressive disclosure of complexity and "token minimization" in API design for Next.js and Vercel. (not read: fetch limit)
- [My CTO Daily Driver (James Stanier)](https://theengineeringmanager.substack.com/p/my-cto-daily-driver) — How a CTO runs a personal Claude Code workspace with memory and custom slash commands wired to Linear, Notion and BetterStack. (not read: fetch limit)
- [The peril of laziness lost (Bryan Cantrill)](https://bcantrill.dtrace.org/2026/04/12/the-peril-of-laziness-lost/) — Argues laziness is what pushes programmers to build abstractions; LLMs don't have it, so without human constraints the code loses efficiency and maintainability. (not read: fetch limit)
- [99% of our code is AI-written: here is what that actually means (Peter Pang, TinyFish)](https://www.tinyfish.ai/blog/99-percent-of-our-code-is-ai-written-here-is-what-that-actually-means) — A team's account of shipping mostly AI-written production code using feature gates, a self-healing feedback loop and an agent-driven bug-fixing process. (not read: fetch limit)

## Packages and tools

- [Tolaria](https://github.com/refactoringhq) — Luca Rossi's open-source app built entirely by AI agents, used as a case study for AI quality gates · area: utilities
- [CodeScene](https://codescene.com/) — Code health and hotspot analysis, used as one of Tolaria's merge gates · area: build-tooling
- [Claude Code](https://www.anthropic.com/claude-code) — Coding agent; CLAUDE.md holds the project's quality rules · area: ai-llm
- [Agentforce](https://www.salesforce.com/agentforce/) — Salesforce's AI agent platform, with Agent Script now open source · area: ai-llm
- [Next.js](https://www.npmjs.com/package/next) — Example of progressive disclosure: a few lines to start, same stack at scale · area: web-frameworks

## Worth learning next

- Wiring code-health checks (coverage thresholds, complexity limits) into CI for a Node.js repo that uses coding agents.
- Writing ADRs so that "misaligned code" is visible: record the product assumptions behind each abstraction.
- API design for progressive disclosure in your own backend SDKs and internal libraries.

## Source

- Issue on the web: https://refactoring.fm/p/bad-code-progressive-complexity-and
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19dcdc1a93c50fca)
