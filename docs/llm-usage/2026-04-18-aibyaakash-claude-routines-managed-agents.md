---
title: "Claude Routines and Managed Agents + Opus-4.7 = Magic"
source: "AI by Aakash"
date: 2026-04-18
topic: llm-usage
tags: [claude-code, agent-infrastructure, automation, code-review, anthropic, ai-news]
link: "https://www.aibyaakash.com/p/claude-routines-managed-agents"
gmail_thread: "19d9d98669fde8b8"
---

## Summary

A weekly AI roundup plus a builder's guide to two Anthropic releases. The news section covers Opus 4.7 (with Mythos Preview shown in the same benchmark table), Perplexity rebuilding Mint, Shopify's AI Toolkit giving coding agents write access to store backends, Claude Code's /ultrareview, Chrome Skills and Windsurf 2.0 with Devin. The deep dive explains Claude Routines (scheduled or triggered Claude Code cloud sessions) and Claude Managed Agents (a hosted runtime for agents you ship to users), with ready-to-adapt prompts for a competitor brief, a team digest, a PR reviewer, a dependency audit, a bug-to-PR agent, a security scanner and an API migration agent.

## Key takeaways

- Routines automate your own recurring work; Managed Agents run agents you ship to other people. Routines are a saved prompt plus connectors plus a trigger (schedule with a one-hour minimum, webhook, or GitHub event) running as a full Claude Code session in the cloud.
- Routines are stateless between runs: persist each run's output (for example to a Notion page) and read it back at the start of the next run, and remove every connector a Routine does not need, since all connected integrations are usable by default.
- Failure modes to design for: webhook triggers do not retry (at-most-once delivery), Managed Agent sessions are capped at several hours (checkpoint long jobs), and a failed Routine fails silently, so check run history after the first scheduled run.
- Managed Agents split the agent (model, prompt, tools, MCP servers, permissions), the environment (a sandboxed container with Python, Node.js and Go and configurable network rules) and the session (an append-only event log); credentials live in a vault outside the sandbox and are proxied in, so a hijacked prompt cannot read raw tokens.
- Pricing quoted: $0.08 per session-hour (idle free) plus tokens; a 10-minute Sonnet session with 50K input and 5K output tokens is roughly $0.17 total.
- Scope limits are the most important guardrail: the bug-to-PR prompt stops and escalates if a fix needs more than three files, and nothing merges without human approval. Sentry's version (Seer diagnosis plus a Managed Agent that writes the patch) was built by one engineer in weeks.
- A useful automated PR review checks contract breaks in downstream callers, whether error handlers match real failure modes, and whether tests cover changed branches, not just style; use a cheaper model (Sonnet) for anything that runs on every PR, and scope it to changed files plus direct imports on large monorepos.

## Links

The email links are tracking redirects and the pages could not be opened, so items are listed by title.

### News

- Claude Opus 4.7 announcement — Anthropic's launch post positioning it as the best public model for agentic coding. (not read: fetch limit)
- Opus 4.7 vs Mythos Preview comparison chart — The launch table showing the gated model about 13 points ahead on SWE-bench Pro and Terminal-Bench. (not read: fetch limit)
- Claude Mythos Preview — Anthropic's page on the security-gated model. (not read: fetch limit)
- Mythos Preview system card — Source of the 181 vs 2 Firefox exploit runs figure. (not read: fetch limit)
- Perplexity rebuilds Mint — Plaid bank integration inside Perplexity Computer, budgeting as a retention feature. (not read: fetch limit)
- Shopify AI Toolkit — Gives AI coding agents write access to products, orders, inventory and SEO across store backends. (not read: fetch limit)
- Claude Code /ultrareview — Parallel cloud reviewers that cross-confirm each flagged bug before reporting it. (not read: fetch limit)
- Skills in Chrome — Saved prompts runnable on any page with a slash command. (not read: fetch limit)
- Windsurf 2.0 with Devin — IDE that hands planned tasks to Devin to open PRs in the background. (not read: fetch limit)
- Reports on the Cognition-Windsurf deal — ARR and reported price behind Cognition's purchase of Windsurf's remaining business. (not read: fetch limit)

### Resources

- 36 Claude Code plugins worth installing — A review of 101 official plugins across eight categories. (not read: fetch limit)
- Dwarkesh Patel's interview with Jensen Huang — A combative podcast probing NVIDIA's public claims. (not read: fetch limit)
- Sentry's write-up on Seer plus Managed Agents — Over a million root-cause analyses a year and reviews on 600k+ PRs a month. (not read: fetch limit)
- Claude Managed Agents docs — Quickstart for defining agents, environments and sessions on the API. (not read: fetch limit)

## Packages and tools

- [Arize Phoenix](https://github.com/Arize-ai/phoenix) — Open-source LLM tracing and evaluation (issue sponsor). · area: observability
- [VoxCPM](https://github.com/OpenBMB/VoxCPM) — Open voice-cloning TTS; VoxCPM2 adds 30 languages and 48 kHz output on consumer GPUs. · area: ai-llm
- [Claude Code](https://github.com/anthropics/claude-code) — Agentic coding CLI that Routines run as cloud sessions. · area: ai-llm

## Worth learning next

- Idempotent, at-most-once-safe handling for webhook-triggered automations.
- Credential isolation for agents: vaults and proxied tool calls instead of secrets in the sandbox.
- Writing review prompts that check contracts and failure handling, then measuring their precision on real PRs.

## Source

- Issue on the web: https://www.aibyaakash.com/p/claude-routines-managed-agents
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19d9d98669fde8b8)
