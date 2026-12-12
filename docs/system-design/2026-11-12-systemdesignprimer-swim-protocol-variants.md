---
title: "SWIM Protocol and Variants"
source: "System Design Primer"
date: 2026-11-12
topic: system-design
tags: [distributed-systems, failure-detection, gossip, membership]
link: "https://systemdesignprimer.substack.com/p/swim-protocol-and-variants"
gmail_thread: "1a1d0025184b931c"
---

## Summary

A short scan of SWIM, the gossip-based membership and failure-detection protocol. It explains why all-to-all heartbeats stop scaling (load grows with the square of cluster size) and how SWIM keeps per-node load constant with random probing, indirect probes and a suspect state. It also highlights HashiCorp's Lifeguard extension, which targets false positives caused by slow accusers.

## Key takeaways

- All-to-all heartbeats among 1,000 nodes cost about a million messages per interval; past a few thousand nodes the failure detector consumes the capacity you added.
- SWIM: each interval a node pings one random peer; on no ack it asks k other peers to ping the target indirectly, so one bad network path cannot convict a healthy node.
- Unanswered targets become *suspect*, not dead, and get a window to refute it before being declared failed.
- Membership changes piggyback on the probe messages and spread epidemically, so per-node load stays flat as the cluster grows.
- False "dead" verdicts often come from an overloaded accuser processing acks late; Lifeguard has a node stretch its own timeouts when it detects it is slow, cutting false positives roughly 50x in HashiCorp's tests.
- Know your suspect timeout: it is the trade-off between detection speed and false failovers.

## Links

- [SWIM Protocol and Variants](https://systemdesignprimer.substack.com/p/swim-protocol-and-variants) — The post itself, a short scan with no outbound links. It contrasts all-to-all heartbeats with SWIM's random and indirect probing and suspect state, and points to HashiCorp's Lifeguard extension; the full deep dive is still queued.

## Packages and tools

- [memberlist](https://github.com/hashicorp/memberlist) — HashiCorp's Go library for gossip-based membership and failure detection, built on SWIM with the Lifeguard extensions the post describes (it underpins Consul and Serf). · area: devops-infra

## Worth learning next

- How Consul/Serf (memberlist) implement SWIM and Lifeguard.
- How Kubernetes node heartbeats (Lease objects) and Kafka's KRaft controller detect failed members.

## Source

- Issue on the web: https://systemdesignprimer.substack.com/p/swim-protocol-and-variants
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a1d0025184b931c)
