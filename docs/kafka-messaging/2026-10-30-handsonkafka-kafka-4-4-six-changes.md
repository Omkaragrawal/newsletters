---
title: "Kafka 4.4 Is Out: The 6 Changes Worth Your Time"
source: "Hands On Kafka"
date: 2026-10-30
topic: kafka-messaging
tags: [kafka, kafka-streams, message-queues, kubernetes, migrations]
link: "https://handsonkafka.substack.com/p/kafka-44-is-out-the-6-changes-worth"
gmail_thread: "1a18a13ae01d2deb"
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

## Links

- [Apache Kafka 4.4.0 release announcement](https://kafka.apache.org/blog/2026/10/22/apache-kafka-4.4.0-release-announcement/) — The Apache project's post for 4.4.0, a release of 25 KIPs and about 960 commits since 4.3.0; it highlights dead-letter queues for share groups, transactional Kafka Streams state stores, broker-side custom Streams task assignors and controller unregistration, and notes the deprecation of `broker.id` and some Yammer metrics.

## Packages and tools

- [Apache Kafka](https://kafka.apache.org) — Distributed event streaming platform; 4.4.0 adds share-group dead-letter queues, transactional Streams state stores, delayed tiered-storage uploads and DNS-retrying bootstrap, and deprecates `broker.id`. · area: messaging-queues
- [Kafka Streams](https://kafka.apache.org/documentation/streams/) — Stream processing library; 4.4 adds opt-in transactional state stores (KIP-892) and custom task assignors for broker-side Streams groups (KIP-1357). · area: messaging-queues
- [Kafka CLI tools](https://kafka.apache.org/documentation/#basic_ops) — `kafka-storage` formatting is no longer forward-compatible (KIP-1170), and `kafka-cluster.sh` gains an api-versions command (KIP-1220). · area: cli-terminal
- [RocksDB](https://rocksdb.org) — Embedded key-value store behind Kafka Streams state stores. · area: databases-orms
- [RabbitMQ](https://www.rabbitmq.com) — Message broker named as a job-queue system that share groups with DLQs can now replace. · area: messaging-queues
- [Amazon SQS](https://aws.amazon.com/sqs/) — Managed queue service, the other job-queue option share groups now compete with. · area: messaging-queues
- [Kubernetes](https://kubernetes.io) — Container orchestrator where DNS churn makes the bootstrap retry change (KIP-909) useful. · area: devops-infra
- [Apache ZooKeeper](https://zookeeper.apache.org) — Old Kafka metadata store; clusters older than 4.0 should migrate off it via 3.9. · area: devops-infra
- [Helm](https://helm.sh) — Kubernetes package manager; its charts are a place to search for `broker.id` settings. · area: devops-infra
- [Terraform](https://www.terraform.io) — Infrastructure-as-code tool; its configs are another place to search for `broker.id`. · area: devops-infra

## Worth learning next

- Kafka share groups vs consumer groups, and dead-letter handling patterns for job-queue workloads.
- Exactly-once semantics in Kafka Streams and how RocksDB state stores are restored from changelogs.

## Source

- Issue on the web: https://handsonkafka.substack.com/p/kafka-44-is-out-the-6-changes-worth
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a18a13ae01d2deb)
