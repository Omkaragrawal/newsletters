---
title: "How software engineering is changing: a tale of two eras"
source: "The Pragmatic Engineer"
date: 2026-11-03
topic: llm-usage
tags: [coding-agents, code-review, developer-productivity, migrations]
link: "https://newsletter.pragmaticengineer.com/p/how-software-engineering-is-changing"
gmail_thread: "1a1a25f9208500ce"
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

## Links

### The winning essay

- [Neil Kakkar](https://neilkakkar.com/) — The winning essayist's site; he is a London-based developer with nine years of experience who was first engineer at an AI-native startup after working at PostHog (summary from the article)
- [Cumulative merged PRs chart](https://neilkakkar.com/assets/html/two-eras-charts.html?card=cumulative-merged-prs) — Interactive chart comparing his cumulative merged pull requests at PostHog and at Tano over time (summary from the article)
- [Merged PRs per month chart](https://neilkakkar.com/assets/html/two-eras-charts.html?card=merged-prs-per-month) — Interactive chart of monthly merged PRs in each era, showing the roughly 11x jump (summary from the article)
- [Work areas heatmap: PostHog](https://neilkakkar.com/assets/html/work-areas-heatmap.html?card=areas-posthog) — Interactive heatmap of how many projects overlapped at once at PostHog (summary from the article)
- [Work areas heatmap: Tano](https://neilkakkar.com/assets/html/work-areas-heatmap.html?card=areas-tano) — The same heatmap for Tano, far more crowded with parallel work streams (summary from the article)
- [Shape of a day: PostHog](https://neilkakkar.com/assets/html/shape-of-a-day-charts.html?card=day-strip-posthog) — Interactive chart showing PRs at PostHog were mostly opened between 10am and 3pm (summary from the article)
- [Shape of a day: Tano](https://neilkakkar.com/assets/html/shape-of-a-day-charts.html?card=day-strip-tano) — The same chart for Tano, where PRs spread across the whole working day (summary from the article)
- [PRs opened by hour](https://neilkakkar.com/assets/html/shape-of-a-day-charts.html?card=prs-opened-by-hour) — Share of PRs opened per hour in both eras, much steadier through the day with agents (summary from the article)
- [AI made me braver](https://neilkakkar.com/ai-made-me-braver.html) — Neil argues AI has made him braver as well as faster: it shrinks the gap between a daunting idea and a working prototype, and the quick build-test-fix loop lets him take on bigger projects and stay calm when things break.
- [AGENTS.md](https://agents.md) — The open convention for repository context files that coding agents read, which Neil writes so teammates can onboard quickly with AI (summary from the article)
- [Persons on events](https://posthog.com/blog/persons-on-events) — PostHog's post on merging person data into the events table (release 1.41.0), which speeds up person-based queries and lets insights use person properties as they were at event time, at the cost of some identity-merging edge cases and more storage; the essay cites it as a year-long pre-AI migration.
- [PostgreSQL CREATE INDEX](https://www.postgresql.org/docs/current/sql-createindex.html) — Postgres docs for CREATE INDEX, including the CONCURRENTLY option that builds an index without blocking writes on large tables (summary from the article)
- [Agentic coding is straining CI](https://claude.com/resources/articles/agentic-coding-is-straining-ci-heres-how-we-scaled-test-impact-analysis-at-anthropic) — Anthropic's CI job volume grew 25x in six months, overwhelming its test impact analysis service; after three stopgaps (a bigger machine, sharding, daily restarts) the team rebuilt it as a stateless, horizontally scalable service on an in-memory store and advises planning for exponential growth.
- [Redesigning source control](https://www.anthropic.com/research/redesigning-source-control) — Anthropic's post on replacing Git with its own Scion system once merges passed 30,000 a day, cited as the next bottleneck after CI (summary from the article)

## Packages and tools

- [Claude Code](https://www.npmjs.com/package/@anthropic-ai/claude-code) — Anthropic's coding agent (desktop and CLI) that Neil runs as many parallel sessions · area: ai-llm
- [Claude Code GitHub Actions](https://github.com/anthropics/claude-code-action) — GitHub Action that runs Claude for automated PR review, which replaced mandatory human review at Tano · area: ai-llm
- [PostHog](https://posthog.com/) — Product analytics platform, Neil's pre-AI employer and the baseline for his comparison · area: observability
- [ClickHouse](https://clickhouse.com/) — Column-oriented analytics database used for PostHog-style event queries · area: databases-orms
- [PostgreSQL](https://www.postgresql.org/) — Relational database whose migrations and concurrent index builds feature in the pre-AI examples · area: databases-orms

## Worth learning next

- Running Postgres index creation and schema changes concurrently (CREATE INDEX CONCURRENTLY, expand/contract) from a Node.js migration tool.
- Setting up an AI code-review step in GitHub Actions with project-specific rules.

## Source

- Issue on the web: https://newsletter.pragmaticengineer.com/p/how-software-engineering-is-changing
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a1a25f9208500ce)
