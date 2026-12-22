---
title: "AI Agents Just Rediscovered the Dual-Write Problem"
source: "System Design Classroom"
date: 2026-09-26
topic: system-design
tags: [idempotency, dual-write, durable-execution, payments, ai-agents]
link: "https://newsletter.systemdesignclassroom.com/p/ai-agents-just-rediscovered-the-dual-write-problem"
gmail_thread: "1a0dd895ab3c02c9"
---

## Summary

A case study of an AI support agent that issues a refund, crashes before recording the provider's response, resumes from its checkpoint and refunds the customer twice. It argues that agent workflows hit the classic dual-write problem whenever a tool changes the outside world, and lays out a design for an effectively-once business effect: separate conversation, workflow and effect state; give each action a durable identity; log intent before executing; treat timeouts as UNKNOWN and reconcile; bind approvals to state versions; and crash-test the failure window. The issue is sponsored by Inngest, whose durable steps are used in examples.

## Key takeaways

- Agent state has three layers: conversation (messages, tool results), workflow (which steps started, completed, failed, await approval) and effect (refund issued, email sent). A saved conversation or completed step does not prove an external effect happened.
- Retries give at-least-once execution; an effectively-once effect needs a stable action identity, idempotency, durable state and reconciliation together.
- Key the action to the business intent (`refund:order-4821:request-3`), not the HTTP request or the order (partial refunds are legitimate), reuse it on every attempt, and keep your own action history longer than the provider's idempotency-key retention. Stripe caps keys at 255 characters.
- Agent proposes, deterministic code authorises and writes an intent record (UNIQUE on `actionId`, immutable payload), and a worker reading an outbox or AUTHORIZED rows submits it.
- A timeout means UNKNOWN, not FAILED: reconcile by querying the provider, retry only on authoritative "not accepted", and escalate to a human after a set number of failed reconciliations (for example three within 24 hours). FAILED_FINAL needs authoritative evidence and a business fallback (store credit, manual transfer).
- Generate the idempotency key outside the durable step; a `uuid()` inside `step.run()` changes on every retry. You need checkpointing, workflow-level dedup of duplicate events, and business idempotency.
- Approvals go stale: bind them to order version, amount, currency and expiry, and in one transaction reserve the amount only if the version still matches while moving AUTHORIZED to SUBMITTING (optimistic concurrency).
- Test crashes before the call, after the provider accepts but before saving, during reconciliation, and with two concurrent workers; monitor actions stuck in SUBMITTING or UNKNOWN.

## Links

- [AI Agents Just Rediscovered the Dual-Write Problem](https://newsletter.systemdesignclassroom.com/p/ai-agents-just-rediscovered-the-dual-write-problem) — The post itself; no other content links.

## Packages and tools

- [Inngest](https://www.inngest.com/) — Durable workflow platform (sponsor) with checkpointed `step.run()` and `step.waitForEvent()` for approvals. · area: messaging-queues

## Worth learning next

- An action/intent table with states (AUTHORIZED, SUBMITTING, UNKNOWN, SUCCEEDED, FAILED_FINAL) for payment-gateway calls in a Node.js service.
- Reconciliation jobs against payment-gateway APIs and webhooks, and alerting on stuck states.

## Source

- Issue on the web: https://newsletter.systemdesignclassroom.com/p/ai-agents-just-rediscovered-the-dual-write-problem
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0dd895ab3c02c9)
