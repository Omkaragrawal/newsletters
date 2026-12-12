---
title: "Human PRs, repetitions, and weekly readings!"
source: "Refactoring"
date: 2026-11-30
topic: engineering-career
tags: [code-review, ai-coding, developer-productivity, pull-requests]
link: "https://refactoring.fm/p/human-prs-repetitions-and-weekly"
gmail_thread: "1a22c60d94e063f1"
---

## Summary

A Monday Ideas edition on how AI coding is changing team workflows. DX data from 500+ engineering orgs shows more PRs, each larger and waiting longer for review; Lara Hogan's interviews with Staff+ engineers point at under-diligenced AI-generated PRs as a key friction. It adds a rule of thumb for investing in automation and three recommended readings.

## Key takeaways

- DX AI Impact Report: developers open far more PRs, but each PR is more than 2x larger and waits 2x longer for first review.
- Staff+ engineers' main complaint: AI-generated PRs with shallow testing, no check for existing patterns, and code that does not quite fit the context.
- Write PRs for a human reviewer (short, documented, clear) and set explicit team expectations for what "done" means for AI-generated code; your AI's sloppiness should not become a reviewer's job.
- "If you've done something twice, don't do it a third time": as engineers manage agents, improving the harness/pipeline often beats closing the next ticket.
- Readings: Will Larson on reaching 100+ merged PRs a week by removing bottlenecks one by one (CI/CD, stale docs, cloud agents, approvals, verification); James Stanier on focus as a convex curve, where constant reprioritisation never reaches the steep part.
- Simon Willison's three inflection points of the past year: Claude Opus 4.5 making coding agents dependable by default, "Fable class" models that can be given a goal and tools and left to work, and models becoming good at 3D and game design.

## Links

### Last week's essay

- [Durable execution for AI agents](https://refactoring.fm/p/durable-execution-for-agents) — How to make agents run reliably for hours: checkpoint each step so failures are recoverable, keep task state outside the agent in an orchestrator, wake agents on time or events, keep run records for observability and evals, and add flow control for many concurrent agents.

### Write PRs for humans

- [Understanding Engineers' Needs — with Lara Hogan](https://refactoring.fm/p/understanding-engineers-needs-with) — Podcast episode 65 with Lara Hogan on how strong teams adopt AI, AHA meetings for shared learning, and the BICEPS model of core needs at work.

### Don't do it three times

- [Community wisdom: developer productivity, AI wins, and next events](https://refactoring.fm/p/community-wisdom-developer-productivity) — Recap of a Refactoring community session on productivity that favours improving the system over closing the next task and notes that morale and invisible work resist metrics.

### Weekly readings

- [Shipping 100+ PRs to production in a week](https://lethain.com/passing-100-prs-in-a-week/) — Will Larson reports peaking at 170 merged PRs in seven days at Imprint, mostly from an internal cloud agent harness, after fixing CI/CD, docs, issue structure, approvals and verification in turn, and warns that PR counts do not measure the difficulty of the work.
- [My agents are moving to the cloud](https://refactoring.fm/p/my-agents-are-moving-to-the-cloud) — Luca explains moving his agent orchestration off his laptop to a cloud bot and splitting one orchestrator into specialised agents for product, editorial, sponsorship and metrics work.
- [Three LLM inflection points in twelve months](https://simonwillison.net/2026/Nov/24/llm-inflection-points/) — Write-up of Simon Willison's AI Engineer Code Summit keynote on the three jumps in coding-agent ability over the past year, ending with models that build convincing 3D scenes and fun games.
- [Focus as a convex curve](https://open.substack.com/pub/theengineeringmanager/p/focus-as-a-convex-curve) — James Stanier uses fund manager Nick Sleep's patient, concentrated investing to argue that returns from focus accelerate over time, so teams that keep switching priorities never get past the flat early part of the curve.

## Packages and tools

- [Claude Code](https://www.claude.com/product/claude-code) — Anthropic's agentic coding tool; Simon Willison marks Claude Opus 4.5 as the point where it became reliable by default. · area: ai-llm

## Worth learning next

- Team PR guidelines for AI-assisted changes (size limits, test evidence, context in the description) as a backend lead.
- Measuring review latency and PR size in your own team's delivery metrics.

## Source

- Issue on the web: https://refactoring.fm/p/human-prs-repetitions-and-weekly
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a22c60d94e063f1)
