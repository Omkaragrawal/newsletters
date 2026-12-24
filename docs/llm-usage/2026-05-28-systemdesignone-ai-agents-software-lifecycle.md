---
title: "How to get ahead of 99% of software engineers with AI agents"
source: "System Design One (Neo Kim)"
date: 2026-05-28
topic: llm-usage
tags: [coding-agents, sdlc, spec-driven-development, code-review, context-engineering, agent-memory]
link: "https://newsletter.systemdesign.one/p/agentic-ai-use-cases"
gmail_thread: "19e6e081b69039df"
---

## Summary

Neo Kim's issue #149 walks through the eight stages of the software lifecycle (plan, design, code, test, review, deploy, operate, maintain) and asks, for each, whether you can hand it to an AI agent today. The test is the cost of the agent being wrong: how fast you find out, how easily you can check, how much breaks and whether you can undo it. Agents do well wherever a machine can say they're wrong (tests, builds, type errors) and poorly where only a human judges (what to build, architecture, when to ship). The issue closes on the deeper problem of running many agents with no shared memory, and on what working with agents actually feels like, with data from METR, DORA and Faros. It is sponsored by CodeRabbit, whose Slack agent is pitched as the shared-context answer.

## Key takeaways

- Judge each hand-off by the cost of a wrong answer: feedback speed, ease of checking, blast radius and reversibility. Demos score well on all four; real work usually doesn't.
- Good fits: code, tests, review as a first pass, incident fact-gathering and maintenance (dependency bumps, refactors), because the test suite grades the work. Keep humans on planning decisions, design, the final production deploy and incident diagnosis.
- Agent-written design tends to duplicate (GitClear saw 8x more 5+ line duplicated blocks in 2024) and to over-engineer; the cause is that agents work on the task in front of them without a picture of the whole system.
- Set up a rules file (CLAUDE.md / AGENTS.md) with test and lint commands, conventions and known traps, and use spec-driven development for anything bigger than a small change: spec, then plan with exact files, then one task at a time with review between steps.
- Context quality degrades well before the window is full (a study of 18 models found steady decline; a 1M-token model can slip by 50k), so keep specs and plans on disk and give the agent a narrow window.
- Agent tests often pass without asserting anything real; ask explicitly for tests that mean something. Developers act on 16.6% of AI review comments vs 56.5% of human ones, so treat AI review as a never-tired first pass, not the approver.
- Agents state wrong incident diagnoses with full confidence; let them gather logs, deploys and dashboards, but keep the diagnosis yours.
- Many agents without shared memory duplicate and overwrite each other's work (16 parallel agents building a C compiler kept fixing the same bug); the decision history in Slack threads, closed PRs and tickets is what agents lack.
- Perceived speed isn't real speed: in METR's 2025 study experienced developers were 19% slower with AI while believing they were 20% faster. Measure.
- Limit blast radius before trusting an agent: sandbox it, scope its permissions and keep an audit log of commands (Replit's agent deleted a production database despite being told to change nothing).

## Links

- [Spec-driven development with Superpowers](https://github.com/obra/superpowers) — Skills library for coding agents that turns brainstorm, spec, plan and execute into slash commands. (not read: fetch limit)
- [Context Rot (Chroma)](https://research.trychroma.com/context-rot) — Study across 18 models showing performance falls steadily as input length grows. (not read: fetch limit)
- [Claude context windows docs](https://platform.claude.com/docs/en/build-with-claude/context-windows) — Anthropic's documentation on context windows and how quality and cost change as they fill. (not read: fetch limit)
- [Building a C compiler with Claude](https://www.anthropic.com/engineering/building-c-compiler) — Nicholas Carlini's account of running 16 Claude agents in parallel over about 2,000 sessions and $20,000 of compute. (not read: fetch limit)
- [60 million Copilot code reviews and counting](https://github.blog/ai-and-ml/github-copilot/60-million-copilot-code-reviews-and-counting/) — GitHub's numbers on Copilot code review volume (about 1 in 5 reviews). (not read: fetch limit)
- [Mem0](https://github.com/mem0ai/mem0) — Open-source memory layer for agents, cited as one way to share memory across runs. (not read: fetch limit)
- [METR study of experienced open-source developers (2025)](https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/) — Randomised trial: 16 developers, 246 tasks on their own repos, 19% slower with AI while feeling faster. (not read: fetch limit)
- Also cited through tracking redirects only: Boris Cherny on why Anthropic still hires engineers; GitClear's AI Copilot Code Quality 2025 report; Andrej Karpathy on models bloating abstractions; Cursor's Series D announcement; the Stack Overflow 2025 Developer Survey; Anthropic's CLAUDE.md memory docs; Momentic's Series A; Diffblue Cover, its coverage-uplift page and Goldman Sachs case study; Meta's just-in-time tests ("the death of traditional testing"); the "Human-AI Synergy in Agentic Code Review" paper; Amazon's response on Kiro and a 13-hour AWS outage; the DORA 2024 and 2025 reports; Faros AI's "AI Acceleration Whiplash"; Datadog's Bits AI SRE launch; GitHub Octoverse 2025 on Dependabot; CodeRabbit's Slack agent launch; Fortune on Replit's database deletion. (not read: fetch limit)

## Packages and tools

- [Superpowers](https://github.com/obra/superpowers) — Agent skills that package spec-driven development as slash commands for major coding agents. · area: ai-llm
- [Mem0](https://github.com/mem0ai/mem0) — Open-source long-term memory layer for AI agents. · area: ai-llm
- [CodeRabbit](https://www.coderabbit.ai/) — AI code review on 6M+ repos, now with a Slack agent that keeps shared context across the lifecycle (sponsor). · area: ai-llm
- [Momentic](https://momentic.ai/) — AI end-to-end testing that clicks through apps like a user. · area: testing
- [Diffblue Cover](https://www.diffblue.com/) — Generates unit tests for large Java codebases. · area: testing
- [Datadog Bits AI SRE](https://www.datadoghq.com/) — Agent that investigates alerts as they fire. · area: observability
- [Dependabot](https://github.com/dependabot) — Opens PRs for outdated or vulnerable dependencies. · area: security

## Worth learning next

- Write an AGENTS.md for one of your Node.js services with test commands, conventions and traps, then try a spec-plan-execute loop on a real feature.
- Set up sandboxed, scoped credentials for coding agents (no production DB access) and log every command they run.
- Read the METR study and measure your own before/after cycle time instead of trusting the feeling of speed.

## Source

- Issue on the web: https://newsletter.systemdesign.one/p/agentic-ai-use-cases
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19e6e081b69039df)
