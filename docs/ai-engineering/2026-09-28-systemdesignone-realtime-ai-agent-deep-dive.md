---
title: "Realtime AI Agent - A Deep Dive"
source: "System Design One"
date: 2026-09-28
topic: ai-engineering
tags: [agents, webhooks, event-driven, idempotency, reliability]
link: "https://newsletter.systemdesign.one/p/event-driven-ai-agent-architecture"
gmail_thread: "1a0e8c8a9a7f1a2c"
---

## Summary

A sponsored deep dive (partner: Svix, a webhook delivery platform) on making agents "real-time": resuming workflows when external events arrive (payment cleared, deployment done, human approval) instead of polling. It separates streaming (continuous data, like token output or voice) from webhooks (discrete events), then covers what production webhook delivery needs: retries with backoff and durable storage, HMAC signatures with timestamps and key rotation, idempotency via stable event IDs, throttling and per-endpoint isolation, out-of-order handling, delivery logs and replay, and SSRF protection on outbound calls. It ends with agent-side patterns and a build-vs-buy section.

## Key takeaways

- Give every event a stable ID that never changes across retries; consumers dedupe on it so a lost acknowledgement cannot trigger the same payment action twice.
- Verify HMAC-SHA256 signatures over ID + timestamp + raw body and reject requests outside a timestamp window to stop replays; support two secrets during rotation.
- Never assume order: check a version or timestamp before applying an event (a delayed "update" must not resurrect a cancelled subscription).
- Retry with increasing backoff from durable storage, isolate slow endpoints and throttle per destination so one customer's outage doesn't back up everyone.
- Long-running tool calls should end in a completion event that resumes the workflow by run ID, rather than holding a connection open.
- When sending webhooks to customer URLs, guard against SSRF to internal services.
- Name events clearly (for example `agent.task.completed`), keep payloads minimal and version them.

## Links

- [Realtime AI Agent - A Deep Dive](https://newsletter.systemdesign.one/p/event-driven-ai-agent-architecture) — the post itself; sponsor links were tracking redirects and are omitted.

## Packages and tools

- [Standard Webhooks](https://www.standardwebhooks.com/) — Open spec for webhook headers, signing and verification across providers. · area: http-networking
- [Svix](https://www.svix.com/) — Managed webhook sending and ingest service (the post's sponsor). · area: messaging-queues

## Worth learning next

- Implementing an inbox/dedupe table for webhook consumers.
- Durable workflow engines (Temporal-style) for agents that wait days for an event.

## Source

- Issue on the web: https://newsletter.systemdesign.one/p/event-driven-ai-agent-architecture
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0e8c8a9a7f1a2c)
