---
title: "AI scaffolding, daily feedback, and weekly readings!"
source: "Refactoring"
date: 2026-07-20
topic: engineering-career
tags: [ai-workflows, feedback, engineering-management, ai-coding, automation]
link: "https://refactoring.fm/p/ai-scaffolding-daily-feedback-and"
gmail_thread: "19f7e5bfe032926e"
---

## Summary

A Monday Ideas edition with two short ideas and three readings. First, agents are best used as scaffolding: start a new recurring workflow with an agent to discover its real shape, then move the stable, repeating steps into deterministic code and keep AI only for judgment calls. Second, feedback should be routine rather than an event, built on frequent, specific praise so that corrective feedback lands better. The readings cover shared understanding in AI-built codebases, hidden demand on recovering teams, and reviewing ideas instead of every generated line.

## Key takeaways

- Start a new automation with an agent to learn which steps repeat, what data is messy and where approvals sit, then harden the stable steps into scripts, APIs, cron jobs or workflow definitions; keep AI where flexibility pays and replace it where determinism is cheap.
- Deterministic steps are faster, cheaper and easier to observe and debug than an agent running end to end.
- Make feedback ordinary: tell people every time they do something good, specifically, so they know you watch the whole of their work and don't brace when you ask to give feedback.
- When someone praises a colleague to you in private, ask whether they told the colleague; this spreads routine feedback across the team.
- Fixing a struggling team can surface previously suppressed requests, so the reward for improving is more work; expect to repeat the recovery cycle.

## Links

### Ideas

- [How to Orchestrate AI Workflows](https://refactoring.fm/p/how-to-orchestrate-ai-workflows) — Luca Rossi's full piece: fully agent-driven workflows are quick to build but fail silently, leave dirty state and lack retries and observability, so use agents for a first pass and move routing, retries and scheduling into deterministic code, ending with AI that writes workflow definitions for a stable orchestration layer.
- Interview with coaches Jean Hsu and Cate Huston on feedback — Source of the "praise every good thing" habit; the issue's link to the full interview was not available in the web version. (not read: failed)

### Weekly readings

- [The Tower Keeps Rising](https://lucumr.pocoo.org/2026/7/13/the-tower-keeps-rising/) — Armin Ronacher: agents let individuals change codebases much faster, but large projects rely on a shared understanding that friction (reading each other's code, asking questions) used to keep aligned; without it a codebase fragments like Babel while work goes on with no visible failure.
- [Generated and Suppressed Demand](https://lethain.com/generated-demand/) — Will Larson: in high-growth companies, teams stop asking a struggling team for help, so when that team recovers and becomes visible the hidden requests return and it can fall behind again; it has to repeat the recovery cycle until the hidden backlog is exposed.
- [Control the ideas, not the code](https://antirez.com/news/169) — Antirez: with code cheap to generate, engineers should own design, ideas and quality assurance rather than line-by-line review, documenting each component's design in plain language; young programmers should still build small programs by hand first.

## Worth learning next

- Turning an agent-run workflow into a durable, observable pipeline (queues, retries, idempotent steps) in a Node.js backend.
- Writing plain-language design docs and ADRs that agents and teammates can check changes against.
- Feedback habits for a team lead: frequent specific praise, then corrective feedback.

## Source

- Issue on the web: https://refactoring.fm/p/ai-scaffolding-daily-feedback-and
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19f7e5bfe032926e)
