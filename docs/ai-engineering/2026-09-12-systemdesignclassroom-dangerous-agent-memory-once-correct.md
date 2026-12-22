---
title: "The Most Dangerous Agent Memory Was Once Correct"
source: "System Design Classroom"
date: 2026-09-12
topic: ai-engineering
tags: [agent-memory, data-modeling, versioning, data-deletion, outbox-pattern]
link: "https://newsletter.systemdesignclassroom.com/p/the-most-dangerous-agent-memory-was"
gmail_thread: "1a0959073baaae69"
---

## Summary

Raul Junco argues that agent memory is a data-management problem: memory is evidence, not truth. Using a support agent that wrongly applies an expired 30-day return policy, he lays out how to scope the context window, classify memory types without one database per type, treat memory writes as proposals that the application validates, version policies with effective dates and precedence, retrieve for the decision rather than the conversation, design deletion as a distributed workflow, and test at the boundaries.

## Key takeaways

- Each memory item needs a version, scope, source and a check against authoritative data; retrieval (even a vector search returning both old and new policies) must never decide which rule applies.
- Working, episodic, semantic and procedural memory differ in how they're written, retrieved and removed, not in storage; start with one durable store separated by schemas, indexes and retention rules.
- Treat every model-proposed memory like a pull request: the model may extract text, but the application supplies and validates scope, dates, priority, source and approval, and keeps published policy, support decisions, customer claims and model guesses at different authority levels. Don't make the prompt your policy engine.
- A policy change is not an UPDATE: keep an append-only ledger with states (active, effective, applicable, superseded, archived, deleted), structured match fields (tenant, market, product class, sale type, order date) and explicit precedence; reject unintended overlaps at write time and escalate ties at read time, with the resolver explaining why a policy won.
- Write the ledger entry, the serving projection and an outbox event in one transaction; for critical changes index synchronously (or use a strict short-lived overlay) to avoid read-your-writes bugs from async indexing.
- Read path: load order facts from the system of record, resolve the policy deterministically, then add similar past episodes only if needed. Keep decision authority (resolver) separate from action authority (the refund service's own authorization, limits and idempotency).
- Deletion is more than a TTL: write a tombstone with a deletion generation so reads stop at once, make async workers discard results from an older generation, erase derived copies (summaries, embeddings, caches, eval sets, traces) using provenance, and replay the deletion ledger after any backup restore.
- Test the boundaries: orders one day either side of the effective date, a policy recorded late (bitemporal "what applied" vs "what we knew then"), wrong tenant scope, a deliberately stale index, a delayed embedding job after deletion, and old refund approvals that must not grant new ones.

## Links

- [The Most Dangerous Agent Memory Was Once Correct](https://newsletter.systemdesignclassroom.com/p/the-most-dangerous-agent-memory-was) — The article itself; the sponsor's course link is left out.

## Worth learning next

- Bitemporal data modeling (valid time vs transaction time) in Postgres.
- Transactional outbox with Kafka or SQS to keep search indexes in sync with a source-of-truth ledger.

## Source

- Issue on the web: https://newsletter.systemdesignclassroom.com/p/the-most-dangerous-agent-memory-was
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0959073baaae69)
