---
title: "How an AI Bug Hunter Works"
source: "The AI Engineer"
date: 2026-10-15
topic: ai-engineering
tags: [testing, fault-injection, idempotency, webhooks, coding-agents, authorization]
link: "https://theaiengineer.substack.com/p/how-an-ai-bug-hunter-works"
---

## Summary

An AI bug hunter is an agent that tries to break a running copy of your app instead of reading the code. It works in a sandbox where risky external services are replaced by test modes, emulators, fakes or stubs, and attacks in three ways: injecting faults such as slow, failed or duplicated calls; fuzzing endpoints from the OpenAPI schema; and signing in as two users to look for authorization gaps. A finding only counts once a test reproduces it: red on every run before the fix and green on every run after, with the test committed before the fix and kept read-only for the fixing agent. The article then covers four ways such tests still mislead you: stale stand-ins, race conditions, guessed expected results, and differences between the sandbox and production.

## Key takeaways

- The running example is a Stripe webhook delivered twice that ships an order twice; idempotent handlers that record processed event IDs prevent it.
- Prefer stand-ins in the order fake, stub, mock: the more canned answers you write, the less a passing test proves.
- Schema-based fuzzers (e.g. Schemathesis) find inputs nobody wrote, such as a quantity of -1 that causes a 500 instead of a 400.
- Test with two users and have one request the other's data; single-user tests never find broken object-level authorization.
- A dedupe check followed by a later write is still a race; run concurrent tests many times and then force the interleaving to make it fail reliably.
- Use scheduled contract tests against the provider's real test mode so stubs don't drift from the real event shape.
- Sandbox behaviour differs from production (e.g. Stripe test mode retries for hours, live mode for days), so replay production timing and copy feature flags for money-moving flows.

## Worth learning next

- Make a Node.js webhook handler idempotent with a unique constraint on event ID inside the same transaction as the side effect, and test it with concurrent duplicate deliveries.
- Try Schemathesis or a similar fuzzer against your Express or Fastify API's OpenAPI spec in CI.
