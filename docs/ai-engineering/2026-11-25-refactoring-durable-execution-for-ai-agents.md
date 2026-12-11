---
title: "Durable execution for AI agents"
source: "Refactoring"
date: 2026-11-25
topic: ai-engineering
tags: [ai-agents, durable-execution, reliability, idempotency, workflows]
link: "https://refactoring.fm/p/durable-execution-for-agents"
---

## Summary

As agents take on tasks that run for many hours, they need durable execution: state, failure handling and recovery built the way long-running backend workflows are. Written with input from the Inngest team (a disclosed partnership), the post treats an agent run as a loop of unreliable calls in which each call becomes a checkpointed step, so a crashed run resumes from the last successful step instead of starting over. Only the opening section is in the email; the rest (state outside the sandbox, wake-ups, run records as eval data, when cron is enough) is behind the paywall.

## Key takeaways

- METR's 50% time horizon (how long a task a model finishes half the time) is reportedly doubling every ~3.6 months, so multi-hour and multi-day agent runs are becoming normal.
- Durable execution checkpoints each model, tool or sub-agent call as a step; on failure a new execution skips completed steps and continues.
- Recoverable doesn't mean retry everything: one team runs 60-150-step content pipelines whose functions mostly don't retry, because a bad run that stops is safer than one that ships garbage.
- Split failure ownership three ways: the runtime handles transient errors (timeouts, rate limits, 5xx, dead VMs) with backoff retries; the agent treats semantic failures (odd tool output, failing tests) as information; the database enforces invariants.
- Anything that must never happen twice (sending, charging, publishing) gets a uniqueness constraint or idempotency key in the database, outside the workflow logic.

## Worth learning next

- Durable workflow engines for Node.js (Inngest, Temporal TypeScript SDK) and their step and replay model.
- Idempotency keys and Postgres unique constraints as guards for side effects in agent pipelines.
