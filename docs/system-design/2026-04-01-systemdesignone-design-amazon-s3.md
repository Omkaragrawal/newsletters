---
title: "System Design Interview Question: Design Amazon S3"
source: "The System Design Newsletter"
date: 2026-04-01
topic: system-design
tags: [object-storage, s3, system-design-interview, capacity-estimation, durability]
link: "https://newsletter.systemdesign.one/p/aws-s3-system-design"
gmail_thread: "19d48f62200b712a"
---

## Summary

Guest author Hayk Simonyan works through designing an object store like Amazon S3, which grew from 2 trillion objects in 2013 to over 100 trillion by 2021. The free part explains block vs file vs object storage, key terms (bucket, object, key, versioning, eleven-nines durability), requirements and capacity estimates for 100 PB, the core principle of separating metadata from data (like UNIX inodes), the upload and download flows, and the data store's internals: a stateless routing service, a Raft/Paxos-replicated placement service with a cluster map and heartbeats, and data nodes. The durability, metadata, versioning, multipart upload and garbage-collection sections are behind the paywall.

## Key takeaways

- Object storage trades mutability and latency for scale, durability and cost: a flat namespace of buckets and keys over HTTP, and objects are replaced or versioned, never partially edited; that immutability is what keeps replication and consistency simple.
- Store metadata and data separately: the data store only knows UUIDs and immutable bytes, the metadata store maps bucket plus name to UUID and holds mutable tags and versions, so each can use its own engine, consistency model and scaling.
- Capacity sketch: with 20% small (0.5 MB), 60% medium (32 MB) and 20% large (200 MB) objects the weighted average is about 59 MB, so 100 PB at 40% utilisation is about 680 million objects and about 680 GB of metadata at 1 KB each, which already needs sharding.
- A 7200 RPM disk does only 100-150 random IOPS, so many small objects as separate files will bottleneck; pack small objects into larger files on disk.
- The placement service is the cluster's brain: it tracks every node, rack and AZ through heartbeats (marks a node down after about 15 s of silence) and runs as 5 or 7 nodes under Raft or Paxos, tolerating 2 or 3 failures; never run it as a single instance.
- "Folders" in S3 keys are just a naming convention over a flat namespace, which matters for designing prefix listing.

## Packages and tools

- [Eraser](https://www.eraser.io/) — Diagramming tool used for the post's block diagrams. · area: utilities
- [Amazon S3](https://aws.amazon.com/s3/) — AWS object storage, the system being designed. · area: devops-infra

## Worth learning next

- Erasure coding vs replication for durability, and how eleven nines is reached.
- S3 multipart upload and how to use it from Node.js (AWS SDK v3 `@aws-sdk/lib-storage`).
- Raft basics for the placement and metadata layers.

## Source

- Issue on the web: https://newsletter.systemdesign.one/p/aws-s3-system-design
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19d48f62200b712a)
