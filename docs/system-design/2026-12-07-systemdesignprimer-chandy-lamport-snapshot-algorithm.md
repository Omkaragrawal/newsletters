---
title: "Chandy-Lamport Snapshot Algorithm"
source: "System Design Primer"
date: 2026-12-07
topic: system-design
tags: [distributed-systems, stream-processing, checkpointing, consistency]
link: "https://systemdesignprimer.substack.com/p/chandy-lamport-snapshot-algorithm"
gmail_thread: "1a250c473dcdf67b"
---

## Summary

Explains the 1985 Chandy-Lamport algorithm for taking a consistent snapshot of a distributed system without a global clock or pausing work, the idea behind Apache Flink's checkpoints. It shows why naive "everyone save at 12:00" snapshots lose or duplicate in-flight data and how marker messages fix that. (The email version ends after the core algorithm.)

## Key takeaways

- Synchronised-time snapshots fail because clocks drift and messages in flight are not captured; a $100 transfer can vanish ($900 total) or be counted twice ($1,100) depending on save order.
- A correct snapshot records every process's state plus every channel's state (messages sent but not yet received).
- A snapshot only needs to be a state that could have happened, not one that literally did, which removes the need for a global clock or a pause.
- The initiator saves its state and sends a marker on every outgoing channel; a process saves its state on its first marker, marks that channel empty, forwards markers, and records messages on other incoming channels until their markers arrive.
- It relies on FIFO channels: the marker splits each channel into "before the sender saved" and "after", so in-flight messages are captured exactly once.

## Links

- [Chandy-Lamport Snapshot Algorithm](https://systemdesignprimer.substack.com/p/chandy-lamport-snapshot-algorithm) — The post itself, with no outbound links. The free part shows why clock-based snapshots lose or double-count in-flight money and how markers on FIFO channels split each channel into before and after, ending before the paywall.

## Packages and tools

- [Apache Flink](https://flink.apache.org/) — Stream processing engine; the post names its checkpoints as a production use of the Chandy-Lamport marker idea. · area: messaging-queues

## Worth learning next

- Flink checkpoint barriers and exactly-once with Kafka sources and sinks.
- Kafka transactions and consumer offset commits as a snapshot of stream progress.

## Source

- Issue on the web: https://systemdesignprimer.substack.com/p/chandy-lamport-snapshot-algorithm
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a250c473dcdf67b)
