---
title: "Idempotency Keys"
source: "The Coding Gopher"
date: 2026-12-11
topic: backend-apis
tags: [idempotency, payments, retries, api-design]
link: "https://thecodinggopher.substack.com/p/idempotency-keys"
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

## Worth learning next
- The IETF Idempotency-Key HTTP header draft and Stripe's implementation
- Making the business write and the key update atomic (same transaction or outbox)
- Idempotent consumers in Kafka pipelines
