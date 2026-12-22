---
title: "How to Deal With Errors and Failures in LLM-Powered Applications"
source: "ByteByteGo"
date: 2026-09-07
topic: ai-engineering
tags: [error-handling, resilience, retries, circuit-breaker, rate-limiting, structured-output]
link: "https://blog.bytebytego.com/p/how-to-deal-with-errors-and-failures"
gmail_thread: "1a07c83e903d200f"
---

## Summary

A walkthrough of error handling and resiliency for apps that call LLMs. It separates technical failures (network, timeouts, 429s, 5xx, auth, context length) from semantic ones (bad JSON, hallucinations, wrong tool calls, business-rule violations), then applies classic patterns: classification, retries with backoff and jitter, fallback chains, circuit breakers, and rate limiting with queues and priorities. The emailed version stops at the conclusion; outline items on timeouts, business rules, idempotent tool calls and streaming are not covered in the email body.

## Key takeaways

- Classify every failure first: transient (network, 429, some 5xx) gets a bounded retry or fallback; permanent (bad credentials, unsupported file, malformed request) gets reported, not retried; semantic (invalid JSON, hallucinated product, wrong tool args) gets validated, repaired or sent to human review.
- A 200 response from an LLM API is not success: validate the output against a schema and use the provider's structured-output mode when it exists.
- Retry with a hard attempt limit, exponential backoff (1s, 2s, 4s...) and jitter so thousands of clients don't retry in sync; never retry 401/403 or bad input.
- Build a fallback chain that respects the task: primary model, smaller backup model, cached or canned answer, then a human. Put the backup on a different provider, or one outage kills both paths.
- Use a circuit breaker (closed, open, half-open with a few probe requests) so a failing provider stops consuming resources and user wait time.
- Validate input before calling the model (empty message, file too large, missing email), count tokens before sending, and trim history or retrieved docs to stay inside the context window.
- Agent tool calls can partially complete (a payment succeeds but the confirmation is lost), so they need idempotency keys and state tracking before any retry.
- Cap tokens, document size, retrieved passages, tool calls and total workflow time, and give interactive requests priority over background batch work.

## Links

- [How to Deal With Errors and Failures in LLM-Powered Applications](https://blog.bytebytego.com/p/how-to-deal-with-errors-and-failures) — The article itself; it has no outbound content links besides the sponsor slot.

## Worth learning next

- Implementing a circuit breaker and retry policy around an LLM client in Node.js (for example with a library such as opossum).
- Idempotency keys for agent tool calls that touch payments or external systems.

## Source

- Issue on the web: https://blog.bytebytego.com/p/how-to-deal-with-errors-and-failures
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a07c83e903d200f)
