---
title: "Your AI Agent Won’t Crash. It Will Happily Pay an Invoice Without Approval"
source: "System Design Classroom"
date: 2026-08-22
topic: ai-engineering
tags: [agent-observability, opentelemetry, guardrails, outbox-pattern, idempotency, multi-agent]
link: "https://newsletter.systemdesignclassroom.com/p/your-ai-agent-wont-crash-the-same"
gmail_thread: "1a029627728ec44e"
---

## Summary

Raul Junco walks through a real case: after an acquisition, a team replaced 167+ if statements in an invoice workflow with five agents (Intake, Validation, Approval, Payment and a Supervisor). On real data, a shared invoice template made Intake pick the parent company, so Approval loaded the wrong policy and a $12,400 invoice needing two approvals was paid with one, with no crash and every call returning 200. The article shows how to make agent decisions observable with OpenTelemetry's GenAI semantic conventions plus app-owned attributes, how to express a safety invariant and evaluation, and why a deterministic policy gate with an outbox must sit below the agents.

## Key takeaways

- Agents fail silently: the same input can take a different path, skip a step and still return 200 OK. Logs, metrics and traces explain execution, not decisions, so don't ship until you can record which agents ran, in what order, which tools and policy each chose, what each handed off and which model/prompt version influenced it.
- Use OpenTelemetry GenAI conventions for the shape (invoke_workflow, invoke_agent, chat, execute_tool spans; gen_ai.agent.name, gen_ai.tool.name, gen_ai.tool.call.id) and your own namespace (invoice.*) for business facts such as detected entity, policy entity, required vs recorded approvals and decision.
- Pick one owner for model-call spans and add an integration test that one logical inference produces exactly one GenAI model span, even if retries create several HTTP spans. Set the operation name at span start (samplers decide then) and add results at the end; record Supervisor routing as span events with a target and reason code.
- Write the safety invariant explicitly (detected entity and policy entity both equal the authoritative entity, and approvals satisfy that policy version). A denied payment can mean the guardrail worked; the alert that matters is authorization not allowed AND payment intent created.
- Traces explain, evaluations judge: emit a deterministic gen_ai.evaluation.result (entity-policy consistency, pass/fail) in tests, during rollout and on sampled production traces, without needing another model.
- Observability must never authorize: the Payment agent sends a typed proposal without the authoritative values; a deterministic gate loads entity, approvals and policy version from the system of record in a short transaction (no model or network calls inside), writes the authorization, payment intent and outbox row with an optimistic-concurrency check, and an outbox worker calls the provider with a stable idempotency key.
- Measure outcomes, not activity: eval pass rate, entity-policy mismatches, blocked payments, human reviews and cost per safely processed invoice; more tool calls may mean retries, fewer may mean skipped checks, and a pass-rate drop after a version change should stop the rollout.
- Keep telemetry from leaking data: low-cardinality values (workflow, decision, policy version, reason code) as attributes, an opaque processing ID for lookup, no invoice numbers, vendor details or free-form model output in metric labels; keep approval IDs in the durable authorization record, not telemetry.

## Links

- [OpenTelemetry GenAI semantic conventions](https://github.com/open-telemetry/semantic-conventions-genai) — The in-progress OpenTelemetry vocabulary for observing models, agents, workflows, tools and evaluations. (not read: fetch limit)
- [Agent and workflow spans](https://github.com/open-telemetry/semantic-conventions-genai/blob/main/docs/gen-ai/gen-ai-agent-spans.md) — Defines the invoke_workflow and invoke_agent operations and their attributes. (not read: fetch limit)
- [Model and tool spans](https://github.com/open-telemetry/semantic-conventions-genai/blob/main/docs/gen-ai/gen-ai-spans.md) — Conventions for inference (chat) and execute_tool spans. (not read: fetch limit)
- [GenAI metrics](https://github.com/open-telemetry/semantic-conventions-genai/blob/main/docs/gen-ai/gen-ai-metrics.md) — Metric conventions for operation duration, inference calls, tool calls and token usage. (not read: fetch limit)
- [GenAI events and evaluations](https://github.com/open-telemetry/semantic-conventions-genai/blob/main/docs/gen-ai/gen-ai-events.md) — Event conventions including gen_ai.evaluation.result with name, label, score and explanation. (not read: fetch limit)

## Packages and tools

- [OpenTelemetry](https://opentelemetry.io/) — Vendor-neutral tracing, metrics and logs; its GenAI semantic conventions cover agents, models and tools. · area: observability
- [System.Diagnostics.ActivitySource](https://learn.microsoft.com/dotnet/api/system.diagnostics.activitysource) — .NET API used in the examples to create nested OpenTelemetry spans. · area: observability

## Worth learning next

- Instrumenting a Node.js agent workflow with @opentelemetry/api using GenAI span names and custom business attributes.
- Transactional outbox plus idempotency keys for payment-like side effects triggered by agents (fits webhook and payment-gateway work).

## Source

- Issue on the web: https://newsletter.systemdesignclassroom.com/p/your-ai-agent-wont-crash-the-same
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a029627728ec44e)
