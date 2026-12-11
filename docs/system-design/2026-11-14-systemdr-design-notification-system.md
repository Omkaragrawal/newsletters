---
title: "Design a Notification System (Push, Email, SMS) — Walkthrough"
source: "System Design Interview Roadmap (systemdr)"
date: 2026-11-14
topic: system-design
tags: [notifications, deduplication, rate-limiting, queues, system-design-interview]
link: "https://systemdr.systemdrd.com/p/design-a-notification-system-push"
---

## Summary

A system design walkthrough for a multi-channel notification service, arguing that throughput is the easy part and the real problems are sending too much, sending too late and urgent messages getting stuck behind bulk ones. It proposes a four-question gate every notification passes before reaching a provider, followed by isolated per-channel lanes. The free portion covers the core idea; the build-along with eight checks continues in the full post.

## Key takeaways

- Users "fail" differently from servers: they mute, mark as spam or uninstall. LinkedIn halved email volume and complaints fell over 65%; sending less was the fix.
- Gate 1, dedupe: producers retry, so a dedupe key collapses repeated calls for one event into one notification.
- Gate 2, preferences: check per category and per channel, never a single on/off switch.
- Gate 3, quiet hours: computed in the user's own time zone; non-urgent messages wait, security alerts do not.
- Gate 4, caps: past a frequency cap, fold same-kind messages into a digest.
- Separate lanes per channel (push, email, SMS) with their own workers, retries and rate limits, plus priority separation and expiry of stale events (as Netflix's RENO does). Keep the "critical" list (OTPs, security alerts) short, and record every suppressed or failed send with a reason so support can answer from a query.

## Worth learning next

- Implementing priority lanes with separate Kafka topics or BullMQ queues in Node.js.
- Idempotency keys and dedupe windows in Redis for event-driven notifications.
