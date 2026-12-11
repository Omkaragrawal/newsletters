---
title: "How software engineering is changing: a tale of two eras"
source: "The Pragmatic Engineer"
date: 2026-11-03
topic: llm-usage
tags: [coding-agents, code-review, developer-productivity, migrations]
link: "https://newsletter.pragmaticengineer.com/p/how-software-engineering-is-changing"
---

## Summary

The winning essay from The Pragmatic Engineer's reader challenge compares one engineer's output at a pre-AI startup with an AI-native startup, where they now ship about 11x more PRs (200+ a month). Old constraints such as coordination overhead and mandatory human code review mostly disappeared, replaced by an automated review agent and a fix-forward culture. New constraints appeared: thrashing between many parallel agent sessions, lost shared context, mental fatigue, weaker design, and AI plan limits.

## Key takeaways

- One person owning a feature end to end (design, frontend, backend) with agents beats a small team when the output is well understood.
- A Claude Code review agent in CI replaced human review; each new failure mode is added to its rules, e.g. a list of large tables where blocking migrations are forbidden.
- Real breakages: assuming every currency has 100 minor units instead of using the existing utility, and a non-concurrent index migration on a 6M-row Postgres table that blocked writes and failed deploys.
- Migrations that took a year pre-AI took weeks, turning architecture into a more reversible decision, but missed guardrails caused duplicate payments.
- Cheap fixes encourage reactive "thrashing"; limit concurrency, prioritize sprint goals and keep context in AGENTS.md files to protect the bus factor.
- AI gains are capped if the organization's processes (reviews, CI, source control) don't change with it.

## Worth learning next

- Running Postgres index creation and schema changes concurrently (CREATE INDEX CONCURRENTLY, expand/contract) from a Node.js migration tool.
- Setting up an AI code-review step in GitHub Actions with project-specific rules.
