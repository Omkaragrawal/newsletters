---
title: "Design a Notification System"
source: "The Coding Gopher"
date: 2026-12-21
topic: system-design
tags: [notifications, idempotency, retries, message-queues, system-design-interview]
link: "https://thecodinggopher.substack.com/p/notification-system-design"
gmail_thread: "1a295421286a9c5d"
---

## Summary

An end-to-end design for a push, email, SMS and in-app notification service at around 50M messages a day, arguing that the hard parts are isolation and idempotency rather than sending. It covers a single notification API that dedupes, checks preferences and renders templates before enqueueing; per-channel queues and worker pools; priority lanes so 2FA codes never wait behind a campaign; retries with backoff, jitter and dead-lettering; an idempotency check before every send; and production details such as dead device tokens, one-click unsubscribe, frequency caps and status tracking. It closes with an interview version of the question and how a rubric weights it.

## Key takeaways

- Design for the burst, not the average: 50M a day is under 600 per second, but a campaign can enqueue 10M in minutes. Queues absorb the spike, and isolation stops it hurting urgent traffic.
- Give transactional messages (2FA, password resets, receipts) their own high-priority queue and dedicated workers that bulk traffic can never consume; throttle bulk sends to provider rate limits, and send marketing email from a different domain or IP so spam complaints can't hurt password-reset deliverability.
- One queue and worker pool per channel (Kafka topics or SQS queues) turns one provider's outage into one channel's delay instead of a full outage; SMS gateways are slower and stricter than push services.
- Services call one API with user ID, template ID, data and an idempotency key; it dedupes, checks opt-outs and quiet hours in the user's time zone, looks up addresses, renders per channel and locale, enqueues one message per channel and returns 202 Accepted.
- Queues are at-least-once, so check an idempotency key per (user, notification, channel) right before sending, for example Redis `SET notif:sent:{key} 1 NX EX 86400`. A crash after the provider accepts but before recording can still duplicate once; provider-side idempotency keys narrow it further. Exactly-once delivery to a phone isn't possible.
- Retry provider failures with exponential backoff plus jitter (about 1s, 4s, 16s) and dead-letter after a fixed number of attempts. Delete tokens when APNs returns 410 Unregistered or FCM returns UNREGISTERED, check preferences again at send time, support one-click unsubscribe (RFC 8058) for bulk email, cap frequency with a Redis counter, and log every status change, ingesting delivery callbacks via webhooks.
- In-app notifications need no provider: rows in a database plus a WebSocket or SSE nudge to online clients. Sending synchronously from the request path lets a slow provider slow your checkout endpoint.

## Links

- [Design a Notification System](https://thecodinggopher.substack.com/p/notification-system-design) — The post itself; its other links are course and sale promotions and a mock-interview product page, which are left out.
- [RFC 8058: Signaling one-click functionality for list email headers](https://www.rfc-editor.org/rfc/rfc8058) — The List-Unsubscribe-Post standard the post says Gmail and Yahoo require of bulk senders. (not read: from issue text)

## Packages and tools

- [Apache Kafka](https://kafka.apache.org/) — One option for per-channel and per-priority topics. · area: messaging-queues
- [Amazon SQS](https://aws.amazon.com/sqs/) — Alternative per-channel queues. · area: messaging-queues
- [Redis](https://redis.io/) — Idempotency keys with SET NX EX and per-user frequency-cap counters. · area: databases-orms
- [Apple Push Notification service (APNs)](https://developer.apple.com/documentation/usernotifications) — iOS push provider; 410 Unregistered means delete the token. · area: http-networking
- [Firebase Cloud Messaging (FCM)](https://firebase.google.com/docs/cloud-messaging) — Android push provider; UNREGISTERED means delete the token. · area: http-networking

## Worth learning next

- Build the send-time idempotency check and retry/DLQ flow in a Node.js Kafka or SQS consumer, and test the crash-after-send case.
- Provider webhooks for delivery status (bounces, deliveries) with signature verification and idempotent processing.

## Source

- Issue on the web: https://thecodinggopher.substack.com/p/notification-system-design
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a295421286a9c5d)
