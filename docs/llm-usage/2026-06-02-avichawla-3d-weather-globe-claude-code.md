---
title: "[Hands-on] Build a 3D Weather Globe with Claude Code"
source: "Daily Dose of Data Science"
date: 2026-06-02
topic: llm-usage
tags: [claude-code, mcp, time-series, subagents, agent-orchestration]
link: "https://blog.dailydoseofds.com/p/hands-on-build-a-3d-weather-globe"
gmail_thread: "19e84f400cf6ee69"
---

## Summary

The first half is a sponsored walkthrough: one Claude Code prompt, with the Tiger CLI MCP server connected, provisions a managed TimescaleDB service, creates a hypertable and continuous aggregates, seeds about 25,000 weather rows and builds a Next.js plus Three.js globe with a 10-day time slider. The second half explains Claude Code's new Dynamic Workflows and how they differ from subagents and Agent Teams: Claude writes a JavaScript orchestration script that a runtime executes, fanning work out to many parallel subagents while the main context only sees the converged result.

## Key takeaways

- Dynamic Workflows move the plan out of the model's context into an executable JS script: up to 16 concurrent agents and 1,000 per workflow, resumable after interruption, with agents that try to refute each other's findings until answers converge.
- Subagents report back through one context window and can't talk to each other; Agent Teams share a task list and message each other but get messy past 3 to 5 members and die with the session.
- Calibrate token use on a small, scoped task first and review the execution plan on the first trigger, because a loosely scoped prompt fans out agents needlessly; enterprise plans ship with workflows off until an admin enables them.
- An MCP server for your database lets the agent create the service, schema and seed data in the same session it writes the app.
- TimescaleDB hypertables partition by time automatically, so slider-style range queries touch only the relevant chunks; continuous aggregates serve rollups without rescanning raw rows.

## Links

- [Claude subagents vs agent teams](https://www.dailydoseofds.com/p/claude-subagents-vs-agent-teams/) — The authors' earlier article comparing Claude Code's two older multi-agent primitives, which this issue uses as the baseline for Dynamic Workflows. (not read: fetch limit)

## Packages and tools

- [Claude Code](https://www.anthropic.com/claude-code) — Anthropic's coding agent; this release adds Dynamic Workflows for large parallel fan-out · area: ai-llm
- [Tiger CLI](https://github.com/timescale/tiger-cli) — Open-source (Apache 2.0) CLI and MCP server for Tiger Cloud, installable into Claude Code, Cursor, Codex and others · area: devops-infra
- [TimescaleDB](https://github.com/timescale/timescaledb) — Postgres extension for time-series data with hypertables and continuous aggregates · area: databases-orms
- [Next.js](https://www.npmjs.com/package/next) — React framework used for the dashboard frontend · area: web-frameworks
- [three](https://www.npmjs.com/package/three) — Three.js 3D library used for the globe · area: frontend-ui

## Worth learning next

- Postgres time-series patterns: partitioning by time and materialised rollups
- Orchestrating many coding agents with verification steps
- Giving agents safe, scoped database access through MCP

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/hands-on-build-a-3d-weather-globe
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19e84f400cf6ee69)
