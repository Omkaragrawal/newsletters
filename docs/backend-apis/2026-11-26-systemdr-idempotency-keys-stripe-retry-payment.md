---
title: "Idempotency Keys: How Stripe Makes It Safe to Retry a Payment"
source: "System Design Interview Roadmap (systemdr)"
date: 2026-11-26
topic: backend-apis
tags: [idempotency, payments, retries, api-design]
link: "https://systemdr.systemdrd.com/p/idempotency-keys-how-stripe-makes"
---

## Summary

Explains why a lost response on a payment call leaves the client unable to tell whether the charge happened, and how idempotency keys solve it. It walks through Stripe's documented rules, the retry half (exponential backoff with jitter), a server-side implementation that handles concurrent duplicates, and how to present this at different interview levels.

## Key takeaways

- Natural idempotency covers "set" and "delete" operations; "charge", "create order", "send email" need a client-generated key sent with the original request and every retry.
- Stripe's rules: Idempotency-Key header (UUID v4 suggested, up to 255 chars), saves status and body of the first result and replays it even for 500s, rejects reuse with different parameters, keys can expire after 24 hours, used on POST only.
- Requests that fail validation are not saved, so the client can fix and retry with the same key.
- Server design: look up (account, key); insert it as "in progress" in the same transaction that starts the work so racing retries can't both run; store the final response; on a finished key compare params then replay; on an in-progress key return a conflict.
- Retain keys longer than your longest retry policy; retry with exponential backoff (~2^n) plus jitter to avoid synchronized retry waves.
- For at-least-once queues, use the message ID as the idempotency key and record it with the side effect.
- Useful metrics: replay rate and different-params error rate (reveals client bugs).

## Worth learning next

- Implementing an idempotency middleware in Node.js (Express/Fastify) backed by PostgreSQL unique constraints or Redis SET NX.
- Idempotent Kafka consumers: deduplicating by message key or ID with transactional writes.
- Webhook deduplication for payment-gateway callbacks.
