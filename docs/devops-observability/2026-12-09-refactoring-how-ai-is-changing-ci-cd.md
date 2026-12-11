---
title: "How AI is changing CI/CD"
source: "Refactoring"
date: 2026-12-09
topic: devops-observability
tags: [ci-cd, coding-agents, build-caching, developer-productivity]
link: "https://refactoring.fm/p/how-ai-is-changing-cicd"
---

## Summary

Argues that slow CI is now the main cap on AI coding throughput: when an agent writes a change in 5 minutes, a 15-minute build dominates every iteration. Drawing on Honeycomb's and Stripe's experience and a conversation with the RWX team, it proposes running CI on demand from the CLI, content-based caching so no work is repeated, and DAG-based task execution. The emailed part covers the first two ideas in detail.

## Key takeaways

- Feedback loops cap agent throughput: a 60-minute human session versus a 15-minute CI run is fine; a 5-minute agent change versus the same run is not. Honeycomb's p95 builds went past 13 minutes with more flaky failures as AI code arrived.
- Stripe runs about 50,000 builds a week; its unattended agents merge 1,000+ PRs weekly but get at most two CI rounds each because CI costs tokens, compute and time.
- Let agents run the real pipeline on uncommitted local changes from a CLI, with agent-readable output, instead of only on push or PR events; local test runs are not CI.
- Content-based caching keys each step by its command plus the exact contents of its inputs (like Docker layer caching for the whole pipeline), replacing fragile hand-built lockfile cache keys.
- Stripe's Selective Test Execution records which files each test touches and runs only affected tests: about 5% of the suite on average (median 0.5%) for under 10% of full compute.

## Worth learning next

- Affected-test selection and remote caching for a Node.js monorepo (Nx or Turborepo).
- Making CI output machine-readable so coding agents can act on failures directly.
