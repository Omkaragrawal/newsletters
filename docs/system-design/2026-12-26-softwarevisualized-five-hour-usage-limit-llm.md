---
title: "Designing a five-hour usage limit for an LLM platform"
source: "Software Visualized"
date: 2026-12-26
topic: system-design
tags: [rate-limiting, quotas, postgresql, idempotency, llm-costs, reservations]
link: "https://solutionsarchitect.substack.com/p/designing-a-five-hour-usage-limit"
gmail_thread: "1a2b2af222027895"
---

## Summary

Ali Raza designs a Claude- or Codex-style usage allowance that resets every five hours. Unlike ordinary rate limiting, the cost of an LLM request is unknown until generation ends, so concurrent requests from two tabs can overspend. The design borrows authorize-and-capture from payments: reserve the maximum possible tokens before inference, then settle the actual usage, with PostgreSQL as the source of truth. It covers window semantics, the data model, resets during inference, row locking, crash recovery, sharding to 10 million daily users, failover and credits for multiple models and weekly limits.

## Key takeaways

- Reserve, then settle: hold `input_tokens + enforced_output_cap` (reasoning tokens included) before calling the model, then release the hold and charge `min(actual, held)`; any excess is a platform overage that should alert, not a user charge.
- Every inference record keeps the ID of the window that authorized it, so a request admitted at 2:59 and finished at 3:02 settles against the old window; windows expire for new admissions but are never TTL-deleted.
- Concurrency in PostgreSQL: lock the account's entitlement row (there is no window row yet on first use), use `clock_timestamp()` after acquiring the lock rather than `now()`, and reserve with a conditional `UPDATE ... WHERE assigned - consumed - reserved >= :hold RETURNING id`; commit before dispatching inference, never hold a transaction open during generation.
- A timeout does not tell you whether the provider ran the call: you can neither release nor blindly retry, so correlate with a provider response ID or client key, request cancellation, wait a bounded period (15 minutes here), then waive; a late provider report records actual and waived tokens without touching budgets.
- Keep the balance in PostgreSQL, not Redis, because the reservation and the inference record must commit atomically; use Redis only for request-rate token buckets and concurrency slots, and never let an expired Redis slot release a database reservation.
- Conversation history makes cost quadratic: with 500 tokens per turn, 100,000 tokens buy 200 independent questions but only 19 turns in one conversation (500 × n(n+1)/2).
- At 10M DAU, 50 calls each and a 10x peak, per-token counter updates would mean about 29 million writes per second; reserve, claim and settle need three or four transactions per call, roughly 25 to 34 sharded writers at 7,000 TPS each.

## Links

- Reasoning tokens — Provider documentation on reasoning tokens, which the output cap must include as chargeable output. (not read: from issue text; redirect-only link)
- SELECT FOR UPDATE — PostgreSQL docs on row-level locking, considered for locking the active window. (not read: from issue text; redirect-only link)
- Read Committed isolation level — PostgreSQL docs explaining why a second transaction waits and then sees the newly created window, and rechecks conditions after a concurrent update. (not read: from issue text; redirect-only link)
- clock_timestamp() — PostgreSQL date/time function docs; returns the actual current time rather than the transaction start time. (not read: from issue text; redirect-only link)
- OpenAI background mode — Lets a client look a response up by ID later, one way to learn the outcome of a call after a worker crash. (not read: from issue text; redirect-only link)
- Synchronous replication — PostgreSQL docs on requiring a standby to acknowledge writes before commit returns, used so a failover never loses a reservation. (not read: from issue text; redirect-only link)

## Packages and tools

- [PostgreSQL](https://www.postgresql.org/) — Authoritative store for windows, reservations and inference records; the race tests ran on 16.2. · area: databases-orms
- [Redis](https://redis.io/) — Used only for gateway token buckets and concurrency slots claimed by request ID via a script. · area: databases-orms

## Worth learning next

- Build the reserve and settle flow in a Node.js service with idempotency keys and a conditional UPDATE, then race it with two connections and a barrier.
- Synchronous replication and fencing in PostgreSQL failover (Patroni or a managed equivalent).

## Source

- Issue on the web: https://solutionsarchitect.substack.com/p/designing-a-five-hour-usage-limit
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a2b2af222027895)
