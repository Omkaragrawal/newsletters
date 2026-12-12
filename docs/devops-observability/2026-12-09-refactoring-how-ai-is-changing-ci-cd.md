---
title: "How AI is changing CI/CD"
source: "Refactoring"
date: 2026-12-09
topic: devops-observability
tags: [ci-cd, coding-agents, build-caching, developer-productivity]
link: "https://refactoring.fm/p/how-ai-is-changing-cicd"
gmail_thread: "1a25a77ac6f4e41d"
---

## Summary

Argues that slow CI is now the main cap on AI coding throughput: when an agent writes a change in 5 minutes, a 15-minute build dominates every iteration. Drawing on Honeycomb's and Stripe's experience and a conversation with the RWX team, it proposes running CI on demand from the CLI, content-based caching so no work is repeated, and DAG-based task execution. The emailed part covers the first two ideas in detail.

## Key takeaways

- Feedback loops cap agent throughput: a 60-minute human session versus a 15-minute CI run is fine; a 5-minute agent change versus the same run is not. Honeycomb's p95 builds went past 13 minutes with more flaky failures as AI code arrived.
- Stripe runs about 50,000 builds a week; its unattended agents merge 1,000+ PRs weekly but get at most two CI rounds each because CI costs tokens, compute and time.
- Let agents run the real pipeline on uncommitted local changes from a CLI, with agent-readable output, instead of only on push or PR events; local test runs are not CI.
- Content-based caching keys each step by its command plus the exact contents of its inputs (like Docker layer caching for the whole pipeline), replacing fragile hand-built lockfile cache keys.
- Stripe's Selective Test Execution records which files each test touches and runs only affected tests: about 5% of the suite on average (median 0.5%) for under 10% of full compute.

## Links

- [AI amplifies existing practices: lessons from an AI-first strategy](https://www.honeycomb.io/blog/ai-amplifies-existing-practices-lessons-ai-first-strategy) — Honeycomb reports about 2.5x engineering throughput after going AI-first, and credits continuous delivery, observability, owned agent instruction files and feature flags; AI made good practices pay off more and weak ones hurt more.
- [Introducing the Tolaria Alliance](https://refactoring.fm/p/introducing-the-tolaria-alliance) — Luca announces partners (CodeScene, Codacy, CircleCI, Unblocked) for Tolaria, which has around 18K GitHub stars and 100K downloads, and mentions cutting its build from 15 to 4 minutes.
- [RWX and Honeycomb](https://www.rwx.com/customers/honeycomb) — Case study in which Honeycomb moved CI to RWX and got about 45% faster feedback, half as many build failures and builds around seven minutes, mainly through content-based caching.
- [Selective Test Execution at Stripe](https://stripe.dev/blog/selective-test-execution-at-stripe-fast-ci-for-a-50m-line-ruby-monorepo) — Stripe explains how it intercepts file access with a C++ library to build a test-to-file dependency graph, so CI on its 50M-line Ruby monorepo runs only about 5% of tests per change.
- [Minions: Stripe's one-shot end-to-end coding agents](https://stripe.dev/blog/minions-stripes-one-shot-end-to-end-coding-agents) — Stripe describes unattended agents that work in isolated dev environments and land more than 1,000 merged PRs a week, each still reviewed by a human.

## Packages and tools

- [RWX](https://www.rwx.com) — CI/CD platform built for agentic development: runs pipelines on uncommitted changes from a CLI, gives agent sandboxes the same build config and cache, and uses content-based caching, DAG tasks and SSH debugging · area: devops-infra
- [Honeycomb](https://www.honeycomb.io) — Observability platform whose engineering team is one of the case studies · area: observability
- [Jenkins](https://www.jenkins.io) — Long-standing CI server, cited as the older event-triggered model of CI · area: devops-infra
- [Docker](https://www.docker.com) — Container tooling whose layer caching is the analogy for content-based pipeline caching · area: devops-infra

## Worth learning next

- Affected-test selection and remote caching for a Node.js monorepo (Nx or Turborepo).
- Making CI output machine-readable so coding agents can act on failures directly.

## Source

- Issue on the web: https://refactoring.fm/p/how-ai-is-changing-cicd
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a25a77ac6f4e41d)
