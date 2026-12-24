---
title: "CAP questions almost never appear labeled as \"CAP theorem.\""
source: "System Design Classroom"
date: 2026-03-07
topic: system-design
tags: [cap-theorem, consistency, eventual-consistency, replication, distributed-systems, system-design-interview]
link: "https://newsletter.systemdesignclassroom.com/p/consistency-vs-accuracy-distributed-systems"
gmail_thread: "19cc85c6215284f4"
---

## Summary

Built around an interview question, "can a system be accurate but inconsistent?", the post separates accuracy (the data matches the real-world value) from consistency (in CAP terms, linearizability: every read sees the latest committed write as if there were one global order). With replication the two come apart: replication lag gives you accurate-but-inconsistent reads, and a bad write replicated everywhere gives you consistent-but-wrong data. It then covers the latency cost of coordinated writes and which domains pay it.

## Key takeaways

- Consistency guarantees that nodes agree on the order of writes, not that the data is true; correctness comes from validation, business rules, transactional safeguards and domain logic.
- Strong consistency will replicate a buggy value (a wrong tax rate) to every node just as faithfully as a correct one.
- Accurate but inconsistent is the normal state during replication lag with read replicas, multi-region databases, async replication and eventual consistency; it usually heals itself.
- Coordinated writes cost latency: about 5 ms locally can become 80 to 200 ms across regions, because a quorum or consensus round must acknowledge the write.
- Pay for strong consistency where invariants must hold before commit (balances, payments, ledgers, inventory reservations, where two nodes approving one payment means a double charge); accept eventual consistency for feeds, dashboards, recommendations and caches.
- "Consistency" means different things: replicas agreeing, CAP linearizability or SQL constraints. Say which one you mean in a design discussion.
- Design for the failure mode that hurts least: accurate-but-inconsistent, consistent-but-wrong, or both.

## Worth learning next

- Read-your-writes and session guarantees on top of read replicas (for example routing a user's reads to the primary after a write).
- Quorum reads and writes (R + W > N) and how they change latency.
- Validation and invariant checks at the write path of a payment or ledger service.

## Source

- Issue on the web: https://newsletter.systemdesignclassroom.com/p/consistency-vs-accuracy-distributed-systems
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19cc85c6215284f4)
