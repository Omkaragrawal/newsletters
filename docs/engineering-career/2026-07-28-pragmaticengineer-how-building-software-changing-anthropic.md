---
title: "How building software is changing at Anthropic"
source: "The Pragmatic Engineer"
date: 2026-07-28
topic: engineering-career
tags: [ai-native-teams, coding-agents, code-review, rewrites, verification, case-study]
link: "https://newsletter.pragmaticengineer.com/p/inside-anthropic"
gmail_thread: "19fa970a668087c6"
---

## Summary

Gergely Orosz visited Anthropic and talked with engineers on Claude Platform, Bun and Claude Code, and Applied AI about how AI is changing day-to-day software work. Two case studies anchor the piece: Claude Managed Agents, a six-month platform project that still needed heavy planning, a PRD and a mid-way re-architecture; and Bun's Zig-to-Rust rewrite, done in 11 days with 64 parallel agents and about $165K of tokens. It then lists what changed (fluid prototyping, verification dominating effort, AI code review and testing, fanning work out to many agents, agent-driven issue triage) and what stayed the same (two-pizza teams, planning, PRDs for complex work). The email cuts off partway through the team-level section (paid deep dive).

## Key takeaways

- Verification now dominates: in the Bun rewrite about 15% of the time went to producing the Rust code and 85% to compiling, fixing tests and proving it worked; most tokens go to discovery, prototyping and verification, not implementation.
- A language-independent test suite (Bun's is TypeScript) is what made an AI-driven 535K-line mechanical port safe: passing tests was a high-confidence signal.
- Avoiding merge conflicts with many agents: agents proposed changes but did not write files, and one orchestrator agent made the commits (no git worktrees, which were slow).
- Trust at 100+ PRs a day comes from layered automated checks: strong AI code review, repeated security scans, AI-written fuzzers, and testing run out-of-process from the coding session.
- Bun's automation: every new issue triggers an agent that tries to reproduce it; if it succeeds, another agent writes a fix and must include a test that fails on the released build and passes with the patch, or the PR is auto-rejected.
- Re-test assumptions every model generation: the Claude Code team deleted 80% of its system prompt as the model improved, and some now prefer HTML over Markdown as an output format.
- Managed Agents re-architecture split the agent "brain" (model plus harness) from the "hands" (sandboxes and tools) and the "session" (event log); credentials stay in a vault and are injected only at the egress proxy, never visible to the agent or sandbox.
- What hasn't changed: big infra projects still need upfront architecture, PRDs in shared docs for alignment, and mid-way redesigns; agent reliability is hard because losing the sandbox connection loses state.

## Links

- [Scaling Managed Agents: decoupling the brain from the hands](https://www.anthropic.com/engineering/managed-agents) — Anthropic's engineering post on separating harness, sandboxes and session log behind narrow interfaces. (not read: fetch limit)
- [Bun in Rust](https://bun.com/blog/bun-in-rust) — Jarred Sumner's post on why and how Bun moved from Zig to Rust with AI agents. (not read: fetch limit)
- [What can we learn from Bun's rapid Rust rewrite with AI?](https://newsletter.pragmaticengineer.com/p/the-pulse-what-can-we-learn-from-07f) — The earlier Pragmatic Engineer analysis of the rewrite (see the note from 2026-07-16). (not read: fetch limit)
- Other links in the issue (interviewee profiles, Bun's memory-bug history, Anthropic's vault docs, fuzz testing) came only as tracking redirects. (not read: failed; no clean links in the email)

## Packages and tools

- [Bun](https://bun.com) — JavaScript runtime used by Claude Code, rewritten from Zig to Rust in 11 days. · area: runtime
- [Claude Managed Agents](https://www.anthropic.com/news/managed-agents) — Anthropic's hosted or self-hosted harness for production agents with pluggable sandboxes. · area: ai-llm
- [Claude Code](https://github.com/anthropics/claude-code) — Anthropic's coding agent; its web backend was the first internal customer for Managed Agents. · area: ai-llm
- [CodeRabbit](https://www.coderabbit.ai/) — AI code reviewer run alongside Claude's review on Bun PRs. · area: testing

## Worth learning next

- Characterisation and language-independent test suites as the safety net for large refactors or ports of Node.js services.
- Designing agent infrastructure with credentials injected at an egress proxy instead of handed to the agent.
- Setting up an "issue to reproduction to fix with failing test" agent pipeline for an open-source or internal repo.

## Source

- Issue on the web: https://newsletter.pragmaticengineer.com/p/inside-anthropic
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19fa970a668087c6)
