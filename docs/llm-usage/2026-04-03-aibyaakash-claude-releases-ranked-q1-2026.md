---
title: "I tried all 120 Claude releases this year so you don't have to"
source: "AI by Aakash"
date: 2026-04-03
topic: llm-usage
tags: [claude-code, coding-agents, agent-orchestration, mcp, ai-news]
link: "https://www.aibyaakash.com/p/claude-features-ranked-q1-2026"
gmail_thread: "19d501f21fa2972b"
---

## Summary

Aakash Gupta ranks the 120+ features Anthropic shipped in Q1 2026 into tiers and details the S tier: Claude Code's Auto Mode, Opus 4.6, Agent Teams, Cowork, Connectors and `/loop`. His point is that the launches compound: a model that holds a task for 14+ hours is what makes looping, multi-agent teams and background work viable on real projects. The news section covers the Claude Code source leak (a source map in the npm package), OpenAI's $122B round and the DRAM supply squeeze; A to D tiers are for paid subscribers.

## Key takeaways

- Auto Mode (`claude --enable-auto-mode`) lets Claude decide routine permissions after two safety checks, unlike `--dangerously-skip-permissions`; in the author's refactor test it edited 14 files, ran tests three times and committed with no prompts in 8 minutes, versus about 40 "Allow" clicks before.
- Agent Teams (env `CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=1`, Opus 4.6, research preview) has a lead agent split work across up to 10 teammates sharing a task list; three separate issues became three PRs in 40 minutes, one needing a manual type fix.
- `/loop` re-runs a command on an interval for up to 7 days and 50 tasks per session; the Claude Code team's own patterns are `/loop 5m /babysit` (address review comments), `/loop 30m /slack-feedback` and `/loop 1h /pr-pruner`.
- Connectors are MCP servers behind a toggle; the Figma one let Claude read a frame, build a matching React component, and push spacing changes back to Figma.
- The leak exposed 44 built-but-unshipped feature flags, a background agent (KAIROS), fake tool definitions to poison distillation attempts, and an "undercover mode" for public commits.

## Links

### News

- The Claude Code source leak, the Mythos model's cybersecurity-risk leak and the analysis of what the code contains are linked only through tracking redirects in the email. (not read: fetch limit)
- Reports on Sam Altman's non-binding DRAM letters of intent, the 171% DDR5 price jump and Micron ending its Crucial brand are linked only through tracking redirects. (not read: fetch limit)
- [TRIBE v2: a brain predictive foundation model](https://ai.meta.com/blog/tribe-v2-brain-predictive-foundation-model/) — Meta's open-sourced model that predicts brain responses to what people see, hear and read, at much higher resolution than v1. (not read: fetch limit)
- [From Hierarchy to Intelligence](https://block.xyz/inside/from-hierarchy-to-intelligence) — Jack Dorsey's essay arguing corporate hierarchy exists to route information and AI can now do that routing continuously, framed around Block's job cuts. (not read: fetch limit)
- Google AI Quests (a free AI-literacy game for ages 11 to 14 built with Stanford), OpenAI's $122B round at an $852B valuation and WHOOP's $575M raise are linked only through tracking redirects. (not read: fetch limit)

### S tier

- [Auto Mode coverage (TechCrunch)](https://techcrunch.com/2026/03/24/anthropic-hands-claude-code-more-control-but-keeps-it-on-a-leash/) — Report on Anthropic's launch of Auto Mode, a classifier-gated middle ground between approving every action and skipping permissions. (not read: fetch limit)
- [Agent teams (Claude Code docs)](https://code.claude.com/docs/en/agent-teams) — Official docs for running a lead agent with coordinated teammates over a shared task list. (not read: fetch limit)
- Opus 4.6, Cowork, Connectors (Figma and the 50+ directory), skills, Dispatch and the author's earlier "Ship Features While You Sleep" post are linked only through tracking redirects. (not read: fetch limit)

### Beyond AI

- Short items on Zuckerberg's unused yacht trip and its emissions, the S&P 500's worst quarter since 2022 (forward P/E 19.7x) and why GTA 6 keeps slipping, all via tracking redirects. (not read: fetch limit)

## Packages and tools

- [Claude Code](https://www.npmjs.com/package/@anthropic-ai/claude-code) — Anthropic's terminal coding agent; Q1 added Auto Mode, Agent Teams, `/loop`, Code Review and 1M context. · area: ai-llm

## Worth learning next

- Claude Code permission modes and hooks, so Auto Mode or allowlists cut prompts without letting destructive commands through.
- Multi-agent orchestration with a shared task list and worktrees, and where it fails (type mismatches, merge conflicts).
- Writing MCP servers for your own backend so they show up as connectors.

## Source

- Issue on the web: https://www.aibyaakash.com/p/claude-features-ranked-q1-2026
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19d501f21fa2972b)
