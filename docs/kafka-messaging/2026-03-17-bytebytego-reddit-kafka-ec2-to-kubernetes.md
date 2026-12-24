---
title: "How Reddit Migrated Petabyte-Scale Kafka from EC2 to Kubernetes"
source: "ByteByteGo"
date: 2026-03-17
topic: kafka-messaging
tags: [kafka, kubernetes, migrations, zero-downtime, case-study]
link: "https://blog.bytebytego.com/p/how-reddit-migrated-petabyte-scale"
gmail_thread: "19cfc702f2961ec8"
---

## Summary

ByteByteGo walks through how Reddit moved its whole Kafka fleet (500+ brokers, over a petabyte of live data, tens of millions of messages a second) from EC2 VMs managed with Terraform, Puppet and laptop scripts onto Kubernetes with Strimzi, with zero downtime and no client changes. The work ran in six reversible phases: a DNS facade, freeing broker IDs, a mixed EC2 and Kubernetes cluster via a lightly forked Strimzi operator, gradual data moves with Cruise Control, ZooKeeper-to-KRaft migration, and a hand-off back to standard Strimzi.

## Key takeaways

- Four constraints ruled out whole approaches: no downtime or client config changes (so no cutover, dual-write or replay), metadata can't be rebuilt (new brokers must join the existing cluster), clients were hard-wired to specific broker hostnames, and every step had to be reversible.
- Phase 1 changed nothing in Kafka: new infrastructure-owned DNS names first pointed at the same EC2 brokers and were rolled out to 250+ services with batch PRs. After that, moving traffic meant changing DNS, not client code.
- Strimzi numbers brokers from 0, which EC2 brokers already used, so Reddit doubled the cluster with higher-ID EC2 brokers and retired the originals to free low IDs.
- A small Strimzi fork let both sets of brokers share one cluster: plaintext inter-broker listeners reachable from both sides, the existing EC2 ZooKeeper, and a shared Cruise Control topic. Keep such a fork minimal and plan its removal from day one.
- Cruise Control moved partition leadership and replicas over about a week, with traffic following; it could be paused or reversed at any point.
- Change the control plane only after the data plane is stable: ZooKeeper-to-KRaft came last, once all EC2 brokers were gone, using the documented path.
- General lessons: add a controllable indirection layer (DNS, proxy, gateway) before migrating; protect logical state (metadata) and treat machines as replaceable; a messy but always-recoverable middle beats a clean plan with a point of no return.

## Links

- [What is Strimzi](https://strimzi.io/) — CNCF project that runs Kafka on Kubernetes declaratively through operators handling deployment, upgrades and maintenance. (not read: fetch limit)
- [KRaft: Apache Kafka without ZooKeeper](https://developer.confluent.io/learn/kraft/) — Explainer on Kafka's built-in Raft-based metadata quorum that replaces ZooKeeper. (not read: fetch limit)

The original Reddit Engineering post, "Swapping the Engine Mid-Flight: How We Moved Reddit's Petabyte Scale Kafka Fleet to Kubernetes", is the article's main reference; its clean URL could not be resolved from the email.

## Packages and tools

- [Strimzi](https://github.com/strimzi/strimzi-kafka-operator) — Kubernetes operator for running Apache Kafka clusters declaratively · area: messaging-queues
- [Cruise Control](https://github.com/linkedin/cruise-control) — Automates Kafka partition rebalancing and replica moves across brokers · area: messaging-queues
- [Apache Kafka](https://github.com/apache/kafka) — Distributed event streaming platform; KRaft mode removes the ZooKeeper dependency · area: messaging-queues

## Worth learning next

- Kafka partition reassignment and leadership moves (throttling, ISR) with Cruise Control or `kafka-reassign-partitions`.
- Running Kafka on Kubernetes with Strimzi: storage, rack awareness and listener configuration.
- ZooKeeper-to-KRaft migration steps and what changes for operations.

## Source

- Issue on the web: https://blog.bytebytego.com/p/how-reddit-migrated-petabyte-scale
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19cfc702f2961ec8)
