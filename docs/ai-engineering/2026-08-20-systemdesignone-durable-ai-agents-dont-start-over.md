---
title: "How to Build AI Agents That Don't Start Over When They Fail"
source: "System Design One (Neo Kim)"
date: 2026-08-20
topic: ai-engineering
tags: [durable-execution, agent-reliability, idempotency, checkpointing, long-running-agents]
link: "https://newsletter.systemdesign.one/p/durable-ai-agents"
gmail_thread: "1a020360dc24df68"
---

## Summary

A sponsored but substantive explainer on durable execution for long-running AI agents, using Inngest as the case study. It shows why agent workflows (slow, costly, non-deterministic steps with side effects and human waits) break the plain queue-and-retry model, lists what you would have to build yourself (persisted state, retry policy, idempotency, durable waits, flow control, observability), and then walks through how Inngest re-runs a function from the top while skipping memoised steps. It compares BullMQ, Temporal and Inngest, and closes with what stays your job: idempotent side effects, step boundaries, retry policy and cross-system consistency.

## Key takeaways

- A retry reruns a failed task; a checkpoint remembers completed tasks. For agents, restarting from zero wastes tokens, can change the outcome (LLM output isn't deterministic) and can repeat side effects such as emails or charges.
- Queues (BullMQ, Celery, SQS) give workers, retries and rate limits, but once you need checkpointing, resumability, human-in-the-loop waits and step history you are building a workflow engine around the queue.
- Inngest's model: the function is invoked over HTTP on your own compute and re-runs from the top; each `step.run()` has an ID that is hashed to look up a stored result, so finished steps return their saved output instead of executing. Changing a step's ID makes it a new step.
- Waits shouldn't hold compute: `step.sleep()` and `step.waitForEvent()` (with a timeout path) persist state and resume when the time or event arrives, even days later.
- Classify failures: transient ones (timeouts, 429s) retry per step (default 4 retries after the first attempt), permanent ones (bad API key) are marked non-retriable and go to `onFailure`.
- Durable execution doesn't make external calls idempotent or transactional: use idempotency keys, upserts, existence checks or deterministic IDs, and compensating actions when a payment succeeds but the order write fails.
- Flow control is part of reliability: concurrency limits, throttling, rate limiting (drops excess), debouncing and priority stop one tenant's burst from exhausting LLM quotas and causing retry storms.
- Execution success is not outcome success: attach scores (even later, from human review) to runs to track whether the agent actually did the right thing; bulk replay of failed runs helps after a fix.
- Choosing: BullMQ when you have an infra team and want control, Temporal for complex workflow graphs, Inngest for durable steps around existing application code.

## Links

- [How Inngest functions are executed: Durable Execution](https://www.inngest.com/docs/learn/how-functions-are-executed) — Docs on the re-run-from-the-top model with memoised step results. (not read: fetch limit)
- [Inngest Steps](https://www.inngest.com/docs/learn/inngest-steps) — Docs on steps as the unit of durable work and how step IDs work. (not read: fetch limit)
- [Durable Endpoints](https://www.inngest.com/docs/learn/durable-endpoints) — Docs on user-facing HTTP endpoints whose inner steps are durable. (not read: fetch limit)
- [Durable Endpoints Streaming](https://www.inngest.com/docs/learn/durable-endpoints/streaming) — Docs on streaming output that survives client disconnects. (not read: fetch limit)
- [Flow control](https://www.inngest.com/docs/guides/flow-control) — Guide to concurrency, throttling, rate limiting, debouncing and priority. (not read: fetch limit)
- The issue's other references (Inngest docs on step.run, error handling and retries, idempotency, waiting for events, throttling, observability and metrics, scoring function runs, durable token streaming) were only tracking redirects. (not read: failed)

## Packages and tools

- [inngest](https://www.npmjs.com/package/inngest) — Durable execution SDK for background functions, workflows and agents; `step.run`, `step.sleep`, `step.waitForEvent`, flow control and run scoring. · area: messaging-queues
- [bullmq](https://www.npmjs.com/package/bullmq) — Redis-backed job queue for Node.js with workers, retries, rate limiting and parent-child flows. · area: messaging-queues
- [Temporal](https://github.com/temporalio/temporal) — Workflow-first durable execution platform suited to complex workflow graphs. · area: messaging-queues
- [Celery](https://github.com/celery/celery) — Python distributed task queue. · area: messaging-queues
- [Amazon SQS](https://aws.amazon.com/sqs/) — Managed message queue on AWS. · area: messaging-queues

## Worth learning next

- Wrap a multi-step Node.js job (for example a webhook pipeline that calls an LLM and writes to a DB) in Inngest or Temporal steps and kill the process mid-run to watch it resume.
- Design idempotency keys and compensating actions for payment-then-order style flows; the same patterns apply to financial webhook processing.
- Compare BullMQ flows with a durable execution engine on retries, waits and observability before choosing one for agent workloads.

## Source

- Issue on the web: https://newsletter.systemdesign.one/p/durable-ai-agents
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a020360dc24df68)
