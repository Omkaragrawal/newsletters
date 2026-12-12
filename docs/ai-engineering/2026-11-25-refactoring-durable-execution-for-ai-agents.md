---
title: "Durable execution for AI agents"
source: "Refactoring"
date: 2026-11-25
topic: ai-engineering
tags: [ai-agents, durable-execution, reliability, idempotency, workflows]
link: "https://refactoring.fm/p/durable-execution-for-agents"
gmail_thread: "1a212656475bd3a8"
---

## Summary

As agents take on tasks that run for many hours, they need durable execution: state, failure handling and recovery built the way long-running backend workflows are. Written with input from the Inngest team (a disclosed partnership), the post treats an agent run as a loop of unreliable calls in which each call becomes a checkpointed step, so a crashed run resumes from the last successful step instead of starting over. The full post on the web goes on to cover keeping state outside the sandbox, durable waits and wake-ups, run records as eval data, when plain retries or cron are enough, and whether to build or buy.

## Key takeaways

- METR's 50% time horizon (how long a task a model finishes half the time) is reportedly doubling every ~3.6 months, so multi-hour and multi-day agent runs are becoming normal.
- Durable execution checkpoints each model, tool or sub-agent call as a step; on failure a new execution skips completed steps and continues.
- Recoverable doesn't mean retry everything: one team runs 60-150-step content pipelines whose functions mostly don't retry, because a bad run that stops is safer than one that ships garbage.
- Split failure ownership three ways: the runtime handles transient errors (timeouts, rate limits, 5xx, dead VMs) with backoff retries; the agent treats semantic failures (odd tool output, failing tests) as information; the database enforces invariants.
- Anything that must never happen twice (sending, charging, publishing) gets a uniqueness constraint or idempotency key in the database, outside the workflow logic.
- Keep the orchestrator separate from the sandbox: Ramp's background agent runs code in Modal sandboxes but keeps session state in Cloudflare Durable Objects (one SQLite database per session), and Amp runs its agent loop on servers so idle sandboxes can sleep at no cost.
- Durable waits (for a time, an event, a sub-agent or a human) plus flow control such as concurrency limits and throttling matter as much as checkpoints; Ordinal runs about 1.33M executions a month across 66 workflows and 23 failure handlers with two engineers.
- Step-level run records double as eval and debugging data: Cubic used traces of its review agents to cut false positives by 51%.
- Plain retries are enough for short, stateless or idempotent calls; reach for durable execution when runs are long, stateful or have side effects.

## Links

### In the issue

- [Measuring AI Ability to Complete Long Tasks](https://metr.org/blog/2025-03-19-measuring-ai-ability-to-complete-long-tasks/) — METR's 2025 study introducing the 50% time-horizon metric and finding it doubled roughly every seven months over six years.
- [METR Q4 2026 capability update](https://metr.org/blog/2026-11-20-q4-2026-capability-update/) — Extends the measurements to recent frontier models and puts the doubling time near 3.6 months, while noting models still lag on tasks that are hard to verify or have slow feedback, and that measuring them is getting harder.
- [Frontier](https://frontier.game/) — Luca's browser-based fantasy game with about a thousand AI villagers, built in public as a testbed for long-running agents.
- [Introducing Tolaria for mobile](https://refactoring.fm/p/introducing-tolaria-mobile) — Announces an iOS app for Tolaria with a Markdown editor and Git support, plus a cloud dev environment and faster CI, with a web version planned.
- [How to Run Good Agents in Production](https://refactoring.fm/p/how-to-run-good-agents-in-production) — Earlier Refactoring piece on watching agent runs, drawing boundaries around sensitive data, and adding human checkpoints.
- [Inngest featured customer story](https://www.inngest.com/customers/featured) — A seven-person team publishing around 2,500 articles a month across three brands uses Inngest scheduling and flow control, with a 15-minute cron sweep to catch stragglers.
- [Why we built our background agent](https://engineering.ramp.com/post/why-we-built-our-background-agent) — Ramp explains Inspect, its background coding agent that now writes about 30% of merged PRs, running in Modal sandboxes, and shares its spec.
- [Agents everywhere](https://ampcode.com/news/agents-everywhere) — Amp describes rebuilding its agent as a distributed system on durable execution so the same run can be followed from web, mobile and CLI, with a plugin API.
- [Self-hosted orbs](https://ampcode.com/docs/orbs/self-hosted) — Docs for running Amp's orbs on your own infrastructure through a dispatch program with outbound-only HTTPS and snapshots.
- [Ordinal customer story](https://www.inngest.com/customers/ordinal) — Ordinal grew to about 1.33M Inngest executions a month (up 52%) and from 4 to 66 functions, run by two engineers for more than 1,000 enterprise customers.
- [Cubic customer story](https://www.inngest.com/customers/cubic) — Cubic's multi-agent code review runs on Inngest, and step tracing helped it cut false positives by 51%.

### Resources

- [Orbs overview](https://ampcode.com/docs/orbs) — Amp's docs on orbs, cloud sandboxes that pause and resume with the agent and sync with local work.
- [How to Orchestrate AI Workflows](https://refactoring.fm/p/how-to-orchestrate-ai-workflows) — Refactoring guide to choosing between AI and deterministic steps, using agents as scaffolding that later hardens into code, and a maturity model for AI workflows.

## Packages and tools

- [Inngest](https://www.inngest.com) — Durable execution platform with checkpointed steps, waits, flow control and traces; can be self-hosted as a single binary on SQLite or Postgres · area: devops-infra
- [Modal](https://modal.com) — Serverless compute used by Ramp to run sandboxed agent sessions · area: devops-infra
- [Cloudflare Durable Objects](https://developers.cloudflare.com/durable-objects/) — Stateful serverless objects, each with its own SQLite storage, used by Ramp to hold per-session agent state · area: devops-infra
- [Amp](https://ampcode.com) — Coding agent rebuilt on durable execution, with orbs as cloud sandboxes · area: ai-llm
- [Tolaria](https://refactoring.fm/p/introducing-tolaria-mobile) — Luca's Markdown and Git-based app, now with an iOS client · area: utilities

## Worth learning next

- Durable workflow engines for Node.js (Inngest, Temporal TypeScript SDK) and their step and replay model.
- Idempotency keys and Postgres unique constraints as guards for side effects in agent pipelines.

## Source

- Issue on the web: https://refactoring.fm/p/durable-execution-for-agents
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a212656475bd3a8)
