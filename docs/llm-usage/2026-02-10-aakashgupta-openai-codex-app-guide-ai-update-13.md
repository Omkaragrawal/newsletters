---
title: "OpenAI's Codex is the Best Way to Use ChatGPT: AI Update #13"
source: "Product Growth (Aakash Gupta)"
date: 2026-02-10
topic: llm-usage
tags: [codex, ai-workflow, mcp, git-worktrees, ai-news]
link: "https://www.news.aakashg.com/p/openai-codex-guide"
gmail_thread: "19c44de3985e7ed7"
---

## Summary

A weekly AI update whose deep dive is a practical guide to OpenAI's Codex desktop app, which got GPT-5.3-Codex before ChatGPT did. It covers setup (open a Git repo, pick GPT-5.3-Codex, connect MCP servers for your tools), four PM workflows with full prompts, built-in scheduled automations, mid-turn steering, and developer features: cloud execution, parallel worktrees and an automated PR fix loop. The news section covers Claude Opus 4.6 (1M context, agent teams, fast mode), OpenAI's Frontier agent platform, Anthropic's agent-built C compiler and a round of big AI funding.

## Key takeaways

- Run Codex inside a Git repo: worktrees need it and clean diffs depend on it. Worktrees give several agents isolated checkouts of the same repo (for example one refactoring auth, one fixing bugs, one auditing performance) with no conflicts; finished work is pushed as a PR or handed off to your local checkout.
- MCP servers are what turn the agent from a file editor into a delegation tool: connect tickets (Linear, Jira), support (Zendesk, Intercom), docs, calendar, analytics and GitHub; 3-4 tools take about 10 minutes.
- Scheduled automations run prompts in isolated worktrees while you're offline (weekly competitor scan, daily metrics check, retro prep). A clever one: every Sunday Codex reviews how you used it that week and turns repeated requests into new skills, so the setup improves each week.
- Automated PR loop: with the GitHub MCP server, Codex checks open PRs every 4 hours, addresses review comments and CI failures, and resubmits; the author returned from lunch to find a type error, a style issue and a broken test fixed.
- Mid-turn steering (new in 5.3) lets you correct the agent while it works ("regroup by pain point, not persona") instead of waiting for it to finish and starting over.
- Multi-perspective review prompt: ask for a review of a spec from seven personas (engineering, design, executive, legal, UX research, skeptic, customer), each with top concerns, open questions and a confidence score.
- News: Opus 4.6 has a 1M-token context and agent teams (Anthropic claims 4-5x throughput per developer), plus a fast mode at 6x the price for 2.5x faster output; Anthropic's 16 parallel Claude instances built a 100k-line C compiler for about $20k.

## Links

### Top news

- [Claude Opus 4.6](https://www.anthropic.com/news/claude-opus-4-6) — Anthropic's model release with a 1M-token context window. (not read: fetch limit)
- [Claude Code agent teams](https://code.claude.com/docs/en/agent-teams) — Docs for running several Claude Code instances in parallel, with a lead agent delegating to coordinating teammates. (not read: fetch limit)
- [Claude Code fast mode](https://code.claude.com/docs/en/fast-mode) — Docs for the faster, pricier Opus 4.6 mode (about 2.5x output speed at 6x cost, per the issue). (not read: fetch limit)
- [Introducing OpenAI Frontier](https://openai.com/index/introducing-openai-frontier/) — OpenAI's enterprise hub to build, deploy and manage agents across CRMs, databases and internal tools, with early customers named in the issue. (not read: fetch limit)

### Resources

- [Building a C compiler with a team of parallel Claudes](https://www.anthropic.com/engineering/building-c-compiler) — 16 agents looped in containers, coordinating through git and lock files with heavy test investment; after ~2,000 sessions and ~$20k they built a ~100k-line Rust C compiler that builds Linux 6.9 on x86, ARM and RISC-V, though it still uses GCC for 16-bit boot code and emits slow code.
- [PaperBanana: Automating Academic Illustration for AI Scientists](https://arxiv.org/abs/2601.23265) — Google research on an agent system that generates the figures for research papers. (not read: fetch limit)

### Deep dive

- [Codex app](https://developers.openai.com/codex/app) — Download and docs page for the Codex desktop app (Mac first, Windows later). (not read: failed)
- [GitHub MCP server](https://github.com/github/github-mcp-server) — GitHub's official MCP server, needed for the automated PR review loop. (not read: fetch limit)

## Packages and tools

- [OpenAI Codex](https://openai.com/codex/) — OpenAI's coding agent and desktop app with worktrees, automations, cloud execution and mid-turn steering · area: ai-llm
- [GitHub MCP server](https://github.com/github/github-mcp-server) — Official MCP server exposing repos, issues and PRs to agents · area: ai-llm
- [Claude Code](https://www.anthropic.com/claude-code) — Anthropic's coding agent, now with agent teams and fast mode for Opus 4.6 · area: ai-llm
- [Linear](https://linear.app) — Issue tracker; Codex can create tickets in it through MCP · area: devops-infra
- [PostHog](https://posthog.com) — Product analytics suggested as an MCP data source for synthesis workflows · area: observability

## Worth learning next

- Try git worktrees by hand (`git worktree add`) so you understand what the agent tools do, then run two agents on separate worktrees of a Node.js repo.
- Set up one scheduled agent job against your own repo (dependency audit or flaky-test report) and judge whether the output is worth the cost.

## Source

- Issue on the web: https://www.news.aakashg.com/p/openai-codex-guide
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19c44de3985e7ed7)
