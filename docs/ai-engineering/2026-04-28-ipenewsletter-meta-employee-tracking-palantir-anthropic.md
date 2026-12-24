---
title: "Meta Spying on Employees to Train AI That Will Replace Them"
source: "Last Week in Plain English"
date: 2026-04-28
topic: ai-engineering
tags: [ai-industry, data-privacy, agent-safety, backups, typescript, release-notes]
link: "https://ipenewsletter.substack.com/p/meta-is-spying-on-employees-to-train-ai-that-will-replace-them"
gmail_thread: "19dd36f6770f408d"
---

## Summary

A weekly opinionated tech roundup. The headlines are Meta's mandatory tracking of US employees' keystrokes, mouse movements and screenshots to train computer-use agents, announced the same week as 10% layoffs; Palantir's IRS data-mining contract, NHS data platform and its CEO's manifesto; and the AI capital race (SpaceX/xAI's $60B option on Cursor, Google's up-to-$40B and Amazon's $25B commitments to Anthropic). Shorter items cover an AI coding agent wiping a startup's production database and backups in nine seconds, GPT-5.5 and DeepSeek V4. It closes with an open-source pick (Caveman) and a curated list of releases with upgrade advice.

## Key takeaways

- Keep backups outside the blast radius: an AI agent deleted a startup's production database in 9 seconds, and the backups went too because the host stored them on the same volume.
- TypeScript 7.0 beta is the Go-native compiler: parallel type-checking and early reports of about 10x faster builds with near-full TypeScript 6 compatibility.
- Prisma 7.8 adds `queryPlanCacheMaxSize` for query plan cache control, plus JSON filter and enum parameterisation fixes.
- Computer-use agents need human interaction data; Meta's answer was mandatory employee telemetry with no opt-out, which shows how valuable (and how sensitive) that training data is.
- Output-compression skills such as Caveman claim up to 75% fewer output tokens by making agents answer tersely, a cheap lever on agent cost.
- Big clouds are funding the AI labs they compete with ($65B into Anthropic in a week), so "rivals" are tightly coupled by capital and compute.

## Links

### Headlines

- [Meta to track employee keystrokes and screen activity to train AI agents (Computerworld)](https://www.computerworld.com/article/4161929/meta-to-track-employee-keystrokes-screen-activity-to-train-ai-agents.html) — Coverage of Meta's Model Capability Initiative: logging clicks, keystrokes and periodic screenshots on US staff machines to teach agents how people use computers. The issue links its own source via a redirect. (not read: fetch limit)

### Tidbits

- [Claude-powered coding agent deletes company database and backups in 9 seconds (Tom's Hardware)](https://www.tomshardware.com/tech-industry/artificial-intelligence/claude-powered-ai-coding-agent-deletes-entire-company-database-in-9-seconds-backups-zapped-after-cursor-tool-powered-by-anthropics-claude-goes-rogue) — Report on the startup whose production database and same-volume backups were destroyed by an agent run. (not read: fetch limit)

### Latest releases

- [Announcing TypeScript 7.0 Beta](https://devblogs.microsoft.com/typescript/announcing-typescript-7-0-beta/) — Microsoft's beta post for the native Go port of the compiler with multi-core checking and emit. (not read: fetch limit)

## Packages and tools

- [Caveman](https://github.com/JuliusBrussee/caveman) — SKILL.md and plugin suite that compresses agent output (Lite, Full, Ultra modes), claiming up to 75% fewer output and 46% fewer input tokens · area: ai-llm
- [typescript](https://www.npmjs.com/package/typescript) — 7.0 beta: Go-based compiler with parallel type-checking, about 10x faster builds · area: build-tooling
- [prisma](https://www.npmjs.com/package/prisma) — v7.8.0: query plan cache control, JSON filtering and enum/parameterisation fixes · area: databases-orms
- [react-hook-form](https://www.npmjs.com/package/react-hook-form) — v7.74.0: `setValues` function callbacks and field value preservation fixes · area: frontend-ui
- [react-router](https://www.npmjs.com/package/react-router) — v7.14.2: `generatePath` type safety and middleware redirect fixes · area: web-frameworks
- [Spring Boot](https://github.com/spring-projects/spring-boot) — 4.1.0-RC1: Elasticsearch Docker support, new Kafka options, Redis listeners, OpenTelemetry env vars · area: web-frameworks
- [Remix test](https://github.com/remix-run/remix) — v0.1.0 official test runner with mocking and Playwright-based E2E · area: testing
- [Zed](https://github.com/zed-industries/zed) — v0.233: parallel AI agents and a Threads sidebar for multi-agent work, GPT-5.5 support · area: ai-llm
- [Claude Code](https://www.anthropic.com/claude-code) — v2.1.116: up to 67% faster resume on large sessions, terminal UX and security fixes · area: ai-llm
- [Railway](https://railway.com/) — App hosting platform named in the database-loss incident · area: devops-infra

## Worth learning next

- Backup strategy for Postgres on managed hosts: separate account or bucket, point-in-time recovery, restore drills.
- Guardrails for coding agents with production access (read-only credentials, approval gates, no destructive commands).
- Trying the TypeScript 7 native compiler on a Node.js monorepo and measuring CI time.

## Source

- Issue on the web: https://ipenewsletter.substack.com/p/meta-is-spying-on-employees-to-train-ai-that-will-replace-them
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19dd36f6770f408d)
