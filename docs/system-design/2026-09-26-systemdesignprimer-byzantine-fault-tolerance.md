---
title: "Byzantine Fault Tolerance (BFT)"
source: "System Design Primer"
date: 2026-09-26
topic: system-design
tags: [consensus, fault-tolerance, distributed-systems]
link: "https://systemdesignprimer.substack.com/p/byzantine-fault-tolerance-bft"
gmail_thread: "1a0dcdc68b750b27"
---

## Summary

A short teaser on Byzantine faults: nodes that do not just crash but lie, telling different peers different things with messages that look valid. It explains the supermajority rule BFT consensus uses and why BFT clusters stay small. The full deep dive (PBFT, HotStuff, Tendermint) is promised for a later week.

## Key takeaways

- Crash-fault protocols assume bad nodes go silent; a single equivocating node can stall or corrupt a four-node cluster that only checks for crashes.
- To tolerate f malicious nodes you need at least 3f + 1 nodes, and a value is accepted only when about two-thirds agree, so honest nodes always outnumber liars more than two to one.
- Adding nodes does not keep adding safety cheaply: all-to-all voting makes message complexity grow roughly with the square of node count, so production BFT clusters top out at a few dozen nodes.

## Links

- [Byzantine Fault Tolerance (BFT)](https://systemdesignprimer.substack.com/p/byzantine-fault-tolerance-bft) — The post itself; no other links.

## Worth learning next

- Raft vs PBFT: what crash-only consensus (used by etcd, Kafka KRaft) gives up and why that is fine inside a trusted data centre.
- HotStuff's linear message complexity and why newer chains adopt it.

## Source

- Issue on the web: https://systemdesignprimer.substack.com/p/byzantine-fault-tolerance-bft
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0dcdc68b750b27)
