---
title: "Idempotency Keys: How Stripe Makes It Safe to Retry a Payment"
source: "System Design Interview Roadmap (systemdr)"
date: 2026-11-26
topic: backend-apis
tags: [idempotency, payments, retries, api-design]
link: "https://systemdr.systemdrd.com/p/idempotency-keys-how-stripe-makes"
gmail_thread: "1a215e8a9f201bc9"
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
- The replay-the-saved-500 behaviour is Stripe's API v1 rule. Stripe's current docs say API v2 works differently: a retry does not repeat work that succeeded, and Stripe tries to finish failed or partial work and return an updated response.

## Links

- [Designing robust and predictable APIs with idempotency (Stripe blog)](https://stripe.com/blog/idempotency) — Brandur Leach's 2017 post argues that because networks fail in ways that leave a client unsure whether a request succeeded, APIs should be built for safe retries: idempotency keys for operations like charges that must happen once, and client retries with exponential backoff plus random jitter so a recovering server is not flooded.
- [Idempotent requests (Stripe API docs)](https://docs.stripe.com/api/idempotent_requests) — Stripe's reference for the Idempotency-Key header: keys up to 255 characters (V4 UUIDs suggested, no personal data), the first status and body saved once execution starts and replayed on retries including 500s, an error if parameters differ, keys removed after at least 24 hours, nothing saved for validation failures or concurrent conflicts, and keys meaningful on POST only. It also notes that API v2 behaves differently: retries do not repeat successful work, and Stripe tries to finish failed work instead of replaying the error.

## Packages and tools

- [Stripe API](https://docs.stripe.com/api) — Payments API whose Idempotency-Key header is the model for the key store the article builds. · area: http-networking

## Worth learning next

- Implementing an idempotency middleware in Node.js (Express/Fastify) backed by PostgreSQL unique constraints or Redis SET NX.
- Idempotent Kafka consumers: deduplicating by message key or ID with transactional writes.
- Webhook deduplication for payment-gateway callbacks.

## Source

- Issue on the web: https://systemdr.systemdrd.com/p/idempotency-keys-how-stripe-makes
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a215e8a9f201bc9)
