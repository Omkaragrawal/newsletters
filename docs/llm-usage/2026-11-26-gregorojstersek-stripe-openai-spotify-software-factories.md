---
title: "How Stripe, OpenAI and Spotify Build Software Factories"
source: "Engineering Leadership (Gregor Ojstersek)"
date: 2026-11-26
topic: llm-usage
tags: [coding-agents, ai-assisted-development, code-review, engineering-leadership]
link: "https://newsletter.eng-leadership.com/p/how-stripe-openai-and-spotify-build"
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

## Worth learning next

- Designing well-scoped agent tasks (flaky tests, dependency bumps, lint fixes) wired into CI for a Node.js monorepo.
- Review workflows and guardrails for agent-authored PRs (required checks, CODEOWNERS, spec links).
