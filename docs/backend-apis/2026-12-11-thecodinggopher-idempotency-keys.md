---
title: "Idempotency Keys"
source: "The Coding Gopher"
date: 2026-12-11
topic: backend-apis
tags: [idempotency, payments, retries, api-design]
link: "https://thecodinggopher.substack.com/p/idempotency-keys"
gmail_thread: "1a261f9839af06d4"
---

## Summary
When a payment request times out, the client can't tell whether the request never arrived, succeeded with the response lost, or genuinely failed. Blind retries therefore double-charge in one of those three cases. The fix is an idempotency key: the client generates a unique key per logical operation and resends it on every retry. The server stores the key with the result and replays the stored response for a repeated key instead of doing the work again. The post includes a table schema and handler sketch.

## Key takeaways
- Most clients retry on timeout by default, so an API without idempotency is already double-charging occasionally, and it surfaces as support tickets rather than errors.
- The key moves "is this the same operation?" from server guesswork to explicit client intent: new key means new operation, same key means "the one I already sent".
- Store the key with user id, a request-body hash, status (in_progress or complete), and the response code and body.
- A primary-key insert of an in_progress row makes a concurrent duplicate lose the race. Return 409 while the original is still processing.
- Reject a key reused with a different payload (422) by comparing the request hash.
- Expire old keys after a retention window to bound storage.

## Links

- [Idempotency Keys](https://thecodinggopher.substack.com/p/idempotency-keys) — The issue itself has no outbound content links, only course and sponsorship plugs and image credits. It walks through why a timed-out payment request is ambiguous, gives an idempotency-key table schema and a handler sketch that returns 422 for a reused key with a different body and 409 while the first request is still running, and notes that keys should expire to bound storage. The web and email versions both stop at the paid section on the four details that matter.

## Worth learning next
- The IETF Idempotency-Key HTTP header draft and Stripe's implementation
- Making the business write and the key update atomic (same transaction or outbox)
- Idempotent consumers in Kafka pipelines

## Source

- Issue on the web: https://thecodinggopher.substack.com/p/idempotency-keys
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a261f9839af06d4)
