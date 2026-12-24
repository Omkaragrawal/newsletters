---
title: "How Anthropic Builds AI-Native Engineering Teams"
source: "Engineering Leadership (Gregor Ojstersek)"
date: 2026-07-01
topic: engineering-career
tags: [ai-native-teams, engineering-management, team-structure, product-management, testing, ai-evals]
link: "https://newsletter.eng-leadership.com/p/how-anthropic-builds-ai-native-engineering"
gmail_thread: "19f1e20b84960879"
---

## Summary

Gregor Ojstersek shares what Katelyn Lesse, Head of Platform Engineering at Anthropic, told him about running AI-native engineering teams. Team shape is unchanged (two-pizza cross-functional teams of 5 to 8 engineers with an EM, a PM and a designer), but each team now runs several projects in parallel and nearly every engineer acts as a tech lead. Anthropic sees more need for PMs, has no dedicated QA, leans on the test pyramid plus AI evals, and has AI generate essentially all code while engineers own design and review. The free email ends there; later sections (accountability, tech-agnostic engineers, onboarding) are paywalled.

## Key takeaways

- Keep team size, change the work: ownership, reliability and shared knowledge still need 5 to 8 people, but a team that used to run 1 or 2 projects can run 4 or 5 in parallel.
- When implementation gets cheap, the bottleneck moves to deciding what to build, so Anthropic expects to need more product managers (especially technical PMs), not fewer, unlike OpenAI's reported 30:1 engineer-to-PM ratio; a Prod Ops role helps PMs decide faster.
- No dedicated QA: testing is shared, and because AI writes code fast, they keep many fast unit tests, fewer integration tests and very few end-to-end tests so CI doesn't become the bottleneck.
- Evals are a team-wide job for engineers and PMs, run before new models, products or platform changes reach customers.
- All code is AI-generated, but engineers make the design and architecture calls and then steer agents until the result meets the bar, rather than switching to hand-coding; reviewing AI output is now a top engineering skill.
- Describe the outcome, not the task: say what "done" looks like and what success means. Claude Managed Agents' Outcomes feature has a second agent grade the result against that description and send the coding agent back to iterate.

## Links

- [Claude Managed Agents](https://claude.com/blog/claude-managed-agents) — Anthropic's hosted service for long-running agents, where the Outcomes feature lives. (not read: fetch limit)

Other links in the email (OpenAI's PM ratio, Telnyx and Portkey team setups, the author's AI-native leadership and AI evals articles, Boris Cherny, the Outcomes docs) were tracking redirects without clean URLs.

## Packages and tools

- [Claude Managed Agents](https://claude.com/platform/claude-managed-agents) — Hosted agent runtime; Outcomes has a grader agent check results against a described goal. · area: ai-llm
- [Claude Code](https://github.com/anthropics/claude-code) — Anthropic's coding agent, used for essentially all code. · area: ai-llm

## Worth learning next

- Writing acceptance criteria an agent (or a grader agent) can check automatically.
- Keeping a test pyramid healthy when AI writes most tests: fast unit tests, a thin e2e layer, and CI time budgets.
- How technical PMs and engineers split decision-making when a team runs several projects at once.

## Source

- Issue on the web: https://newsletter.eng-leadership.com/p/how-anthropic-builds-ai-native-engineering
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19f1e20b84960879)
