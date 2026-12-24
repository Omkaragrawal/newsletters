---
title: "The IDE Era Is Over. The Agent Orchestration Era is Now."
source: "Last Week in Plain English"
date: 2026-05-05
topic: llm-usage
tags: [agent-orchestration, coding-agents, cursor, codex, ai-pricing, vendor-lock-in]
link: "https://ipenewsletter.substack.com/p/the-ide-era-is-over-the-agent-orchestration"
gmail_thread: "19df77b0fcb052a2"
---

## Summary

Issue #252 argues that three launches in one week point the same way: engineers moving from writing code to supervising agents that write it. Cursor shipped a proprietary TypeScript SDK exposing its whole agent harness, OpenAI open-sourced Symphony (a spec that turns a Linear board into an always-on Codex control plane), and Warp open-sourced its client and now has its Oz agents write the code while humans triage and verify. TidBits cover the end of cheap inference (Copilot usage billing, Claude Code Pro-plan test), zero-click search, cron jobs versus Temporal, Ghostty leaving GitHub, and AI geopolitics.

## Key takeaways

- The bottleneck in multi-agent coding is now the human's context switching between sessions, so the interface is moving from "manage agent sessions" to "manage work items": Symphony polls the issue tracker, gives each ticket an isolated agent, watches CI, rebases and shepherds the PR.
- Write process down for agents: Symphony's WORKFLOW.md captures the dev lifecycle (pick issue, branch, implement, pass CI, open PR, self-review summary) that used to be tacit senior-engineer knowledge.
- `@cursor/sdk` gives programmatic access to Cursor's indexing, semantic search, MCP, subagents, hooks and sandboxed cloud VMs that keep running and open PRs; convenient, but wiring CI and tooling to a closed SDK is deep lock-in.
- Route by task: cheap in-house models (Composer 2 at about $0.50 per million input tokens) for boilerplate and docs, frontier models for architecture and security review.
- Flat-rate AI coding plans are ending: GitHub Copilot moves to usage-based billing, with annual-plan multipliers reported at 9x for Sonnet and 27x for Opus. Budget for token costs.
- Treat self-reported productivity claims (OpenAI's 500% more landed PRs with no baseline) with caution; agent-caused quality regressions show up slowly.
- Cron jobs fail quietly on retries and partial failures; a durable workflow engine such as Temporal gives retries, state and visibility.

## Links

### The Headlines

- [Cursor SDK (TypeScript) blog post](https://cursor.com/blog/typescript-sdk) — Cursor's announcement of `@cursor/sdk` in public beta, exposing its agent runtime (local or cloud) as a TypeScript API. (not read: fetch limit)
- [Cursor SDK changelog](https://cursor.com/changelog/sdk-release) — Release notes for the SDK and its cloud agent runs. (not read: fetch limit)
- [An open-source spec for Codex orchestration: Symphony](https://openai.com/index/open-source-codex-orchestration-symphony/) — OpenAI's release of Symphony under Apache 2.0, a SPEC.md plus Elixir reference implementation connecting Codex agents to Linear. (not read: fetch limit)
- [Warp is now open-source](https://warp.dev/blog/warp-is-now-open-source) — Warp open-sources its Rust client (AGPL, UI crates MIT) with OpenAI as founding sponsor and moves to agent-written contributions via Oz. (not read: fetch limit)
- [Warp press release](https://www.warp.dev/newsroom/2026/4/28/warp-open-sources-its-agentic-development-environment) — Warp's announcement of the open-source agentic development environment and the Oz cloud agent platform. (not read: fetch limit)

### TidBits

- [Turning Google into an Explorable Knowledge Graph Using Pure k-NN](https://levelup.gitconnected.com/turning-google-into-an-explorable-knowledge-graph-using-pure-k-nn-490613f3080d) — A developer embeds about 800 Google results across 100 queries and uses k-NN to let you click any result and see its semantic neighbours. (not read: fetch limit)
- [Anthropic tests removing Claude Code from the Pro plan](https://www.theregister.com/2026/04/22/anthropic_removes_claude_code_pro/) — Report on Anthropic briefly testing a Pro plan without Claude Code. (not read: fetch limit)
- [GitHub Copilot is moving to usage-based billing](https://github.blog/news-insights/company-news/github-copilot-is-moving-to-usage-based-billing/) — GitHub's announcement that Copilot switches to usage-based billing from June 1. (not read: fetch limit)
- [Model multipliers for annual plans](https://docs.github.com/en/copilot/reference/copilot-billing/model-multipliers-for-annual-plans) — GitHub docs listing per-model request multipliers for annual subscribers. (not read: fetch limit)
- [SparkToro zero-click search study](https://sparktoro.com/blog/2024-zero-click-search-study-for-every-1000-us-google-searches-only-374-clicks-go-to-the-open-web-in-the-eu-its-360/) — Study finding only about 360 to 374 of every 1,000 Google searches send a click to the open web. (not read: fetch limit)
- [How Failing at Fantasy Baseball Made Me Fix My Cron Jobs with Temporal](https://dev.to/prithwish_nath/how-failing-at-fantasy-baseball-made-me-fix-my-cron-jobs-with-temporal-537c) — Why cron jobs break under real conditions and how Temporal fixes retries, failures and data reliability. (not read: fetch limit)
- [China blocks Meta from acquiring AI startup Manus](https://techcrunch.com/2026/04/27/china-vetoes-metas-2b-manus-deal-after-months-long-probe/) — China vetoes Meta's $2B Manus deal, undercutting the practice of relocating Chinese AI startups to Singapore. (not read: fetch limit)
- [Pentagon freezes out Anthropic as it signs deals with AI rivals](https://www.militarytimes.com/news/pentagon-congress/2026/05/01/pentagon-freezes-out-anthropic-as-it-signs-deals-with-ai-rivals/) — The Pentagon signs classified AI deals with several companies while excluding Anthropic over its limits on weapons and surveillance use. (not read: fetch limit)
- [Ghostty is leaving GitHub](https://mitchellh.com/writing/ghostty-leaving-github) — Mitchell Hashimoto explains moving Ghostty off GitHub after Actions outages, a merge-queue regression that reverted merged PRs, and long search outages. (not read: fetch limit)

### Open Source Spotlight

- [DAC on GitHub](https://github.com/bruin-data/dac) — Dashboard-as-code framework (YAML/TSX, AGPL) with a semantic layer, warehouse connectors and an embedded AI agent for editing. (not read: fetch limit)

## Packages and tools

- [@cursor/sdk](https://www.npmjs.com/package/@cursor/sdk) — TypeScript SDK for Cursor's agent harness: indexing, semantic search, MCP, subagents, hooks, sandboxed cloud runs; public beta. · area: ai-llm
- [Symphony](https://openai.com/index/open-source-codex-orchestration-symphony/) — OpenAI's Apache 2.0 spec and reference implementation for issue-tracker-driven Codex agent orchestration. · area: ai-llm
- [Warp](https://github.com/warpdotdev/warp) — Rust agentic terminal and development environment, now open source under AGPL v3. · area: cli-terminal
- [Temporal](https://temporal.io) — Durable workflow engine, suggested as a replacement for fragile cron jobs. · area: devops-infra
- [Ghostty](https://ghostty.org) — Terminal emulator moving off GitHub. · area: cli-terminal
- [DAC](https://github.com/bruin-data/dac) — Dashboard-as-code with semantic layer and AI-assisted editing. · area: utilities
- [Linear](https://linear.app) — Issue tracker used by Symphony's reference implementation. · area: utilities

## Worth learning next

- Temporal (or BullMQ with repeatable jobs) for Node.js background work that needs retries and state, instead of bare cron.
- Writing an agent-facing WORKFLOW.md / AGENTS.md for your own repo: definition of done, CI expectations, review rules.
- Cost modelling for AI coding tools under usage-based billing.

## Source

- Issue on the web: https://ipenewsletter.substack.com/p/the-ide-era-is-over-the-agent-orchestration
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19df77b0fcb052a2)
