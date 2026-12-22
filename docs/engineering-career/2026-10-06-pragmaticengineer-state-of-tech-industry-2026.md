---
title: "The state of the tech industry in 2026"
source: "The Pragmatic Engineer"
date: 2026-10-06
topic: engineering-career
tags: [ai-coding-agents, industry-trends, code-review, engineering-teams, migrations]
link: "https://newsletter.pragmaticengineer.com/p/the-state-of-the-tech-industry-in"
gmail_thread: "1a112101ca16f4dd"
---

## Summary

A written version of Gergely Orosz's LDX3 New York keynote: a snapshot of what has changed in software engineering over the past year, what is broken, what is still the same and what comes next. It draws on visits to OpenAI and Anthropic, conversations at Ramp, Uber and Linear, and unpublished data from GitHub, Factory AI and Linear. The 29-minute talk video is linked from the web version.

## Key takeaways

- What changed: most productive engineers no longer write code by hand and run 5–10 agent sessions in parallel across worktrees; GitHub saw more agent-authored than human-authored PRs in August 2026; agent skills are mainstream; work often starts in Slack ("@Codex, implement this").
- Most mid-size and larger companies built their own agent harness (Ramp Inspect, Stripe Minions, Block Goose, Shopify River, Amazon Kiro and more), and infra teams are becoming agentic-infra teams.
- Migrations that took years now take weeks: Bun ported from Zig to Rust in 11 days, Uber moved 600,000 JUnit 4 tests to JUnit 5 in 4 months, Airbnb and Asana moved thousands of Enzyme test files to React Testing Library in weeks.
- AI cost is an engineering concern: lower-cost open models plus smart model routing deliver most savings; Uber's token use rose while costs stayed flat.
- What broke: code volume and commits now grow exponentially, human code review has become "theatre" (LGTM stamping) with agent-only reviews rising, reliability and quality are down, and CPU capacity is scarce, so teams with dynamic workloads should consider reserving capacity now.
- What stayed: teams (still two-pizza size at Anthropic), planning for complex work, tests and validation (Bun's creator says test writing still takes as long as code writing), and engineers, not PMs or designers, deciding what ships to production.
- Old practices help agents: a "tracer bullet" golden path first (from The Pragmatic Programmer), upfront architecture, unit tests and design patterns.
- What's next: cloud coding agents and harnesses, engineers reading less of the code (Charity Majors: Ops and QA already ship code they did not write), agentic evals in CI/CD, agentic observability, a golden age of rewrites, hiring for AI fluency, and rising value of deep domain knowledge ("when intelligence becomes commonplace, wisdom and charisma matter more").

## Worth learning next

- Building validation layers (tests, evals, preview environments) that let you trust agent-written code
- Domain depth in your industry (for example finance and payments) as a career moat

## Source

- Issue on the web: https://newsletter.pragmaticengineer.com/p/the-state-of-the-tech-industry-in
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a112101ca16f4dd)
