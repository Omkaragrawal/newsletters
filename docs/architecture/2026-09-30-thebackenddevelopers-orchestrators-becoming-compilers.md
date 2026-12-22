---
title: "After the State Machine: Why Orchestrators Are Becoming Compilers"
source: "The Backend Developers"
date: 2026-09-30
topic: architecture
tags: [workflow-orchestration, durable-execution, temporal, state-machines, step-functions]
link: "https://thebackenddevelopers.substack.com/p/after-the-state-machine-why-orchestrators"
gmail_thread: "1a0ee89fbd66d064"
---

## Summary

Argues that workflow orchestrators are shifting from executing hand-written state machines to "compiling" ordinary code or declarative specs into durable, resumable execution plans. Code-first engines (Temporal, Cadence) record every command in an event history and recover from crashes by deterministically replaying workflow code instead of re-running side effects. Declarative engines (AWS Step Functions) start from an explicit state machine but increasingly generate it from higher-level specs. A Temporal Python onboarding workflow shows retries, a 24-hour durable sleep and branching without any explicit states. The author admits the "compiler" framing is not yet settled in published literature.

## Key takeaways

- Workflow code in durable-execution engines must be deterministic: no wall-clock time, randomness, global mutable state or direct I/O inside the workflow; put side effects in activities.
- Replay re-derives state from recorded history without repeating activities, so you don't write "worker died mid-transition" recovery code by hand.
- A durable `workflow.sleep` records a timer and frees the worker; long waits (hours or days) cost nothing while pending.
- Declare retry policies (max attempts, backoff coefficient) on the activity call instead of modelling retry states manually.
- Validate workflow definitions at deploy time (dependencies, cycles, schemas), the way a type checker validates code.
- Separate intent (what the business process must do) from execution strategy (persistence, retries, concurrency), and let the platform own the latter.

## Links

- [After the State Machine: Why Orchestrators Are Becoming Compilers](https://thebackenddevelopers.substack.com/p/after-the-state-machine-why-orchestrators) — the post itself.

## Packages and tools

- [Temporal](https://temporal.io/) — Durable execution platform with SDKs for Python, Go, Java and TypeScript. · area: devops-infra
- [Cadence](https://cadenceworkflow.io/) — Uber's open-source durable workflow engine, Temporal's predecessor. · area: devops-infra
- [AWS Step Functions](https://aws.amazon.com/step-functions/) — Managed declarative state-machine orchestration (Amazon States Language). · area: devops-infra
- [Restate](https://restate.dev/) — Durable execution with durable promises. · area: devops-infra
- [Inngest](https://www.inngest.com/) — Event-driven durable workflows. · area: devops-infra

## Worth learning next

- Temporal TypeScript SDK and workflow versioning for in-flight executions.
- Saga compensation inside durable workflows.

## Source

- Issue on the web: https://thebackenddevelopers.substack.com/p/after-the-state-machine-why-orchestrators
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0ee89fbd66d064)
