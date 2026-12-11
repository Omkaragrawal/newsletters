---
title: "Kafka 4.4 Is Out: The 6 Changes Worth Your Time"
source: "Hands On Kafka"
date: 2026-10-30
topic: kafka-messaging
tags: [kafka, kafka-streams, message-queues, kubernetes, migrations]
link: "https://handsonkafka.substack.com/p/kafka-44-is-out-the-6-changes-worth"
---

## Summary

Apache Kafka 4.4.0 (released October 22) shipped 25 KIPs; this issue picks the six that matter to cluster operators and consumer authors, ordered by how soon they will bite. The most urgent is an upgrade gotcha: storage directories formatted by one version's tools are no longer forward-compatible. Other highlights are dead-letter queues for share groups, transactional Kafka Streams state stores, delayed tiered-storage uploads, DNS-resilient client bootstrap, and the deprecation of broker.id. It ends with upgrade advice by situation.

## Key takeaways

- KIP-1170: kafka-storage-formatted directories are no longer forward-compatible; retest provisioning scripts that format with one version and run another, in staging first.
- KIP-1191: share groups (Kafka queues, production-ready since 4.2) get built-in dead-letter queues for REJECTed records, but only after finalizing share.version at level 2; this removes a major blocker to moving job queues off RabbitMQ/SQS.
- KIP-892: enable.transactional.statestores=true buffers state-store writes and commits them with the EOS transaction, avoiding long store wipes and changelog restores after a mid-commit crash (default off).
- KIP-1241: remote.copy.lag.bytes/ms let brokers delay copying segments to tiered storage to reduce double storage; read the KIP before tuning retention.
- KIP-909: clients keep retrying bootstrap DNS resolution (bootstrap.resolve.timeout.ms, evolving), which helps on Kubernetes during node churn.
- KIP-1232 deprecates broker.id in favour of node.id; grep configs, Helm charts and Terraform now rather than at 5.0.
- Upgrade now if you use share groups or exactly-once Streams with large state; otherwise wait for 4.4.1. Clusters older than 4.0 should prioritise leaving ZooKeeper via 3.9.

## Worth learning next

- Kafka share groups vs consumer groups, and dead-letter handling patterns for job-queue workloads.
- Exactly-once semantics in Kafka Streams and how RocksDB state stores are restored from changelogs.
