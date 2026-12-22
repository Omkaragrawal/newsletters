---
title: "Inside OpenAI's agentic software factory"
source: "The Pragmatic Engineer"
date: 2026-09-15
topic: llm-usage
tags: [software-factory, coding-agents, ai-code-review, ci-cd, deployments]
link: "https://newsletter.pragmaticengineer.com/p/openai-software-factory"
gmail_thread: "1a0a5c1ddac5dd75"
---

## Summary

A deep dive from a visit to OpenAI, based on interviews with seven engineering leads and engineers, on how Codex became the backbone of nearly all work there and how the company runs an agentic "software factory". The emailed part covers adoption across non-engineering teams, the decline of IDEs and the rethinking of pull requests, and the nine-step pipeline from human-defined outcome to agent-handled deploy, monitoring and incident response. Later sections on tooling, scaling for a billion users and API reliability are cut off in the email (free preview only).

## Key takeaways

- Long-running goals drove adoption: once the agent could keep working on a set goal for hours or days, usage jumped, and long threads spawning sub-agents reduced how much a human juggles in parallel.
- Teams package role-specific skills and plugins so a general agent fits their work; documentation lives inside the source repo so agents can find it.
- Code volume broke the pipeline: PRs per engineer grew sharply and some build-test-deploy systems saw about 10x load in six months; native app-store review is now a major shipping bottleneck.
- Code review uses several "domain specialist" review agents instead of one generic reviewer, and changes are classified by risk: high-risk ones get stricter review and a human, low-risk areas can opt in to agent auto-approval.
- After approval, each change gets an agent that handholds the rollout: finds the feature flag, decides success and failure signals, builds its own dashboard and watches production; a "Perf Factory" sifts alerts and proposes fixes for latency regressions.
- The incident bot collects context, proposes mitigations and answers questions in the incident channel but never executes a mitigation without an engineer telling it to; on-call still exists.

## Links

- [Inside OpenAI's agentic software factory](https://newsletter.pragmaticengineer.com/p/openai-software-factory) — The full deep dive, including sections on internal tooling, infrastructure for a billion users, API reliability and how the engineering job is changing. (not read: from issue text)

## Packages and tools

- [Codex](https://github.com/openai/codex) — OpenAI's coding agent (CLI and desktop app) with goal-based long-running tasks, used across OpenAI for engineering and non-engineering work. · area: ai-llm

## Worth learning next

- Risk-based review routing for PRs (path ownership, change classification) in GitHub Actions
- Progressive delivery with feature flags and automated rollout checks
- Keeping architecture docs next to code so agents and new hires can find them

## Source

- Issue on the web: https://newsletter.pragmaticengineer.com/p/openai-software-factory
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0a5c1ddac5dd75)
