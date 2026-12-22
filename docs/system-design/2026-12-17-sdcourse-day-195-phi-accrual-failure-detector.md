---
title: "Day 195: The Phi Accrual Failure Detector"
source: "System Design Course"
date: 2026-12-17
topic: system-design
tags: [failure-detection, heartbeats, distributed-systems, cassandra, fault-tolerance]
link: "https://sdcourse.substack.com/p/day-195-the-phi-accrual-failure-detector"
gmail_thread: "1a28350b4f2fcedc"
---

## Summary

Day 195 of a hands-on distributed systems course replaces a fixed heartbeat timeout with a phi accrual failure detector that learns each node's normal heartbeat rhythm. The build runs phi and the old timeout side by side over three log nodes (steady, jittery, and one with stop-the-world GC pauses), routes traffic only to nodes phi still trusts, and plots phi against suspect and convict lines. The email shows the motivation and the core idea; the build itself is on the web. Paid post: only the free preview is covered.

## Key takeaways

- A fixed timeout asks "has it been longer than X?"; phi asks "given how this node normally behaves, how unlikely is a silence this long?" so a jittery but healthy node isn't evicted for a routine 1.3 s gap.
- phi = -log10(P(next heartbeat arrives even later than now)), computed from a window of recent heartbeat gaps (here the last 200, using their mean and standard deviation). Phi 1 means a 10% chance the "dead" verdict is wrong, phi 3 means 0.1%, phi 8 one in a hundred million.
- Cassandra's `phi_convict_threshold` and Akka Cluster both default to 8.
- The same 1.6 s silence gives phi over 40 for a steady 500 ms node (convict) and about 1.4 for a jittery one (keep): opposite verdicts, both right.
- Split monitoring from interpretation: one detector emits a suspicion level and each consumer picks its own threshold (a router backs off at 3, a repair job waits for 12).
- Every fault-tolerance mechanism (sloppy quorums, hinted handoff) depends on "which nodes are down?"; wrong one way you replay hints to healthy nodes, wrong the other way clients time out waiting on dead ones.

## Links

- [Day 195: The Phi Accrual Failure Detector](https://sdcourse.substack.com/p/day-195-the-phi-accrual-failure-detector) — The lesson itself; the email has no other content links. It credits the 2004 phi accrual paper by Hayashibara and colleagues. (not read: from issue text)

## Packages and tools

- [Apache Cassandra](https://cassandra.apache.org/) — Uses a phi accrual detector with `phi_convict_threshold` defaulting to 8. · area: databases-orms
- [Akka Cluster](https://doc.akka.io/) — Actor cluster toolkit whose failure detector also uses phi accrual with a threshold of 8. · area: devops-infra

## Worth learning next

- Implement a phi accrual detector in Node.js for a service-health checker (ring buffer of gaps, normal CDF, per-consumer thresholds).
- How Kafka and Kubernetes detect failures (session timeouts, heartbeat intervals, liveness probes) and where a fixed timeout causes false evictions.

## Source

- Issue on the web: https://sdcourse.substack.com/p/day-195-the-phi-accrual-failure-detector
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a28350b4f2fcedc)
