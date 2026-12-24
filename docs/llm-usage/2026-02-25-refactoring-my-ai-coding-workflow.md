---
title: "My AI Coding Workflow"
source: "Refactoring"
date: 2026-02-25
topic: llm-usage
tags: [ai-coding-agents, claude-code, code-quality, code-health, agent-orchestration, ai-cost]
link: "https://refactoring.fm/p/my-ai-coding-workflow"
gmail_thread: "19c93e9ee39d326c"
---

## Summary

Luca Rossi reports 17 days of building a real macOS app (Laputa, an offline-first, Markdown-and-git note app built with Tauri, React and Rust) almost entirely with AI: 772 commits, about 20,000 lines, 90% test coverage from 500+ tests and a 9.3/10 code-health score, while he wrote no code and read about 5% of it. He describes the product workflow (a personal OpenClaw agent that turns voice notes into light PRDs and drives Claude Code subagents off a shared Todoist board), how he keeps quality without reading code, what it costs, and why the job now looks like being a small-scale CTO.

## Key takeaways

- Split tech debt into "bad code" (untested, complex, coupled, duplicated) and "misaligned code" (fine code that no longer fits the intent); AI can be forced to avoid the first, the second needs human review of design.
- Make bad code impossible by enforcement, not instructions: 90% coverage, a code-health threshold via the CodeScene MCP and fresh library docs via Context7, written in CLAUDE.md and also checked in CI because the agent sometimes ignores CLAUDE.md.
- To catch misaligned code without reading it, have the agent maintain three docs of rising detail (architecture, key abstractions, getting-started/code map) and review changes to the first two.
- A board-driven async loop works: tasks move Open → In Progress → In Review → Review OK → Done, with an orchestrator agent checking every 30 minutes, avoiding conflicts between concurrent tasks, optimistically merging small fixes and pinging for review.
- Prototype first, iterate after: with implementation this cheap, a rough working version clarifies intent faster than deep up-front specs, which makes the author sceptical of heavy spec-driven development.
- Costs: Claude Code Max at $200/month covered all coding, but the orchestrator on a pay-as-you-go API key averaged about $150/day (~$100/day on product work), close to a salary; testing UI corner cases remains the main bottleneck, while backend logic and state management are usually right first time.

## Links

- [My AI Coding Workflow](https://refactoring.fm/p/my-ai-coding-workflow) — The essay itself, read from the email; its links to the teams the author knows, the AI-teams report, Kent Beck's view on specs, Ralph loops and the Gemini/OpenClaw ban story were tracking redirects that could not be resolved and are omitted.

## Packages and tools

- [Claude Code](https://github.com/anthropics/claude-code) — Coding agent that writes all of the app's code as subagents. · area: ai-llm
- [OpenClaw](https://github.com/openclaw/openclaw) — Personal AI agent used as an always-on orchestrator that turns voice notes into specs and drives Claude Code. · area: ai-llm
- [Tauri](https://github.com/tauri-apps/tauri) — Framework for small desktop apps with a web frontend and Rust backend. · area: frontend-ui
- [CodeScene](https://codescene.com) — Code-health analysis; its MCP server lets the agent check module and function-level smells. · area: build-tooling
- [Context7](https://github.com/upstash/context7) — MCP server that feeds agents up-to-date library docs. · area: ai-llm
- [qmd](https://github.com/tobi/qmd) — Small local search engine for Markdown notes that agents can query. · area: cli-terminal
- [Pencil](https://www.pencil.dev) — Lightweight design tool that saves designs as JSON files an agent can implement from. · area: frontend-ui
- [Todoist](https://todoist.com) — Task board shared between the author and the orchestrator agent. · area: utilities

## Worth learning next

- Add hard quality gates (coverage threshold, complexity/code-health check) to CI for a Node.js service so AI-written changes fail fast instead of relying on prompt rules.
- Keep an agent-maintained architecture and abstractions doc in a repo and review only its diffs.

## Source

- Issue on the web: https://refactoring.fm/p/my-ai-coding-workflow
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19c93e9ee39d326c)
