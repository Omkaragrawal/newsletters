---
title: "Design a Distributed File System (HDFS-style) — Walkthrough"
source: "systemdr"
date: 2026-12-22
topic: system-design
tags: [system-design, file-system, replication, fault-tolerance, interview-prep]
link: "https://systemdr.systemdrd.com/p/design-a-distributed-file-system"
gmail_thread: "1a29bce164576487"
---

## Summary

An interview walkthrough for an HDFS-style distributed file system, where large files are split into blocks across many nodes for parallel processing. The free preview covers step 1, the architecture: a NameNode holding only metadata and DataNodes holding blocks, plus the read and write paths. Paid post: only the free preview is covered.

## Key takeaways

- Separate metadata from data: the NameNode keeps the namespace, file-to-block and block-to-DataNode maps in memory (persisted as EditLog plus FSImage) and never stores file bytes.
- The NameNode is a single point of failure; a hot standby coordinated through ZooKeeper mitigates it.
- DataNodes store blocks (typically 128 MB), send heartbeats every 3 seconds and full block reports every hour.
- Reads never proxy through the NameNode: the client gets block locations and reads each block directly from the closest DataNode.
- Writes use pipeline replication: client to DN1, DN1 to DN2, DN2 to DN3, with all three acking before the next block; replica placement is rack-aware for failure isolation.

## Links

- [Design a Distributed File System (HDFS-style) — Walkthrough](https://systemdr.systemdrd.com/p/design-a-distributed-file-system) — The walkthrough; the email has no other content links. (not read: from issue text)

## Packages and tools

- [Apache Hadoop HDFS](https://hadoop.apache.org/) — Distributed file system whose NameNode/DataNode design is the model here. · area: devops-infra
- [Apache ZooKeeper](https://zookeeper.apache.org/) — Coordination service used for NameNode failover. · area: devops-infra

## Worth learning next

- Compare HDFS's metadata/data split with how S3 or GFS handle metadata scale.
- Heartbeats and failure detection: choosing intervals and timeouts for a Node.js worker fleet.

## Source

- Issue on the web: https://systemdr.systemdrd.com/p/design-a-distributed-file-system
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a29bce164576487)
