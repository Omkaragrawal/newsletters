---
title: "10 Principles for Building Backend Systems Around an LLM"
source: "System Design Nuggets"
date: 2026-12-26
topic: ai-engineering
tags: [structured-output, validation, idempotency, prompt-injection, guardrails]
link: "https://designgurus.substack.com/p/10-principles-for-building-backend"
gmail_thread: "1a2b082b4109e222"
---

## Summary

Treats the LLM as an unusual backend dependency (slow, billed per token, confidently wrong) and gives ten design principles, using a customer-support assistant that issues refunds as the running example. Its opening failures are all backend bugs, not model bugs: the assistant claims a refund happened when no code checked, a timed-out payment call is retried and refunds twice, and resending full conversation history nearly triples the bill. The email carries the first two principles in full; the other eight continue on the web.

## Key takeaways

- Let the model propose and code decide: the model turns messy text into a proposal ("refund order 812, $40"); ordinary code checks ownership against the session user, the refundable amount and an auto-refund limit, routes large amounts to human review, and calls payments with an idempotency key. The user ID, credentials and limits never come from the model.
- Only send "your refund has been issued" after the payment service confirms it; the model's sentence is not evidence that anything happened.
- This split also contains prompt injection: injected text can change what the model proposes but not what the code permits.
- Treat model output like user input at two levels: shape (valid JSON with the right fields, even with provider structured output, since responses can be truncated or refused) and meaning (an amount of 4000 for a $40 order is well-formed but wrong, e.g. cents vs dollars, and only a check against the real order catches it).
- Decide the failure path up front: return the validation error for one correction, stop after a second failure, then fall back to a human or a standard form; track the correction rate as an early warning.
- Retries on payment calls need idempotency keys (for example `refund:<proposal id>`), and long conversations need history trimming or summarisation to keep token cost bounded.

## Links

- [10 Principles for Building Backend Systems Around an LLM](https://designgurus.substack.com/p/10-principles-for-building-backend) — The full guide with all ten principles, worked numbers, code and interview phrasing. (partly read: email shows principles 1 and 2)

## Worth learning next

- Building a "propose, validate, execute" layer in a Node.js service: Zod schemas for model output plus business-rule checks before any side effect.
- Idempotency keys and retry policies for payment-gateway calls triggered by agents.

## Source

- Issue on the web: https://designgurus.substack.com/p/10-principles-for-building-backend
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a2b082b4109e222)
