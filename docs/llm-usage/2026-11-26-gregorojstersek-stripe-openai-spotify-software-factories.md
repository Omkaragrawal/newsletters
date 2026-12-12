---
title: "How Stripe, OpenAI and Spotify Build Software Factories"
source: "Engineering Leadership (Gregor Ojstersek)"
date: 2026-11-26
topic: llm-usage
tags: [coding-agents, ai-assisted-development, code-review, engineering-leadership]
link: "https://newsletter.eng-leadership.com/p/how-stripe-openai-and-spotify-build"
gmail_thread: "1a218dc74a819061"
---

## Summary

The issue looks at what "Software Factory" means now that AI-assisted coding is standard: requirements go into a system that produces working software, with engineers shifting toward problem-solving, orchestration and validation. The free part details Stripe's Minions, in-house agents that one-shot tasks into pull requests that a human still reviews; the OpenAI (data agent, Codex) and Spotify sections are behind the paywall. The author notes that as code writing stops being the bottleneck, review and validation become the new one.

## Key takeaways

- "Software Factory" has no fixed definition; each company means a different level of automation.
- Stripe's Minions run end to end up to PR creation, but a human review is mandatory before merge.
- Minions can be invoked from Slack and from internal tools (docs platform, feature-flag platform, ticketing UI).
- CI-detected flaky tests automatically create tickets that prompt an engineer to hand the fix to an agent, which is a cheap, well-scoped entry point for agents.
- Stripe reported over 1,000 merged PRs a week with fully AI-generated code as of early 2026.
- With generation cheap, the bottleneck moves to review, validation and clear requirements.

## Links

- [Minions: Stripe's one-shot, end-to-end coding agents](https://stripe.dev/blog/minions-stripes-one-shot-end-to-end-coding-agents) — Stripe's introduction to its in-house unattended coding agents: a run usually starts from a Slack message and ends in a CI-passing pull request that a human reviews, with more than a thousand merged each week.
- [Minions: Stripe's one-shot, end-to-end coding agents, Part 2](https://stripe.dev/blog/minions-stripes-one-shot-end-to-end-coding-agents-part-2) — How Minions are built: standard cloud devboxes, a harness forked from Block's goose, blueprints that mix deterministic steps with agent steps, context from rule files and a central MCP server called Toolshed, and capped local lint plus CI rounds before human review.

## Packages and tools

- [Codex](https://openai.com/codex/) — OpenAI's coding agent; the paywalled section covers how OpenAI uses it as a software factory · area: ai-llm
- [Slack](https://slack.com/) — Team chat; the most common place engineers invoke Stripe's Minions from · area: utilities

## Worth learning next

- Designing well-scoped agent tasks (flaky tests, dependency bumps, lint fixes) wired into CI for a Node.js monorepo.
- Review workflows and guardrails for agent-authored PRs (required checks, CODEOWNERS, spec links).

## Source

- Issue on the web: https://newsletter.eng-leadership.com/p/how-stripe-openai-and-spotify-build
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a218dc74a819061)
