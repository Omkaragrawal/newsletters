---
title: "GitHub Rebuilt Git Storage Around One Idea: Only the Pointer Needs Consensus"
source: "Byte-Sized Design"
date: 2026-11-23
topic: system-design
tags: [consensus, object-storage, compare-and-swap, case-study, lsm-tree]
link: "https://read.bytesizeddesign.com/p/github-git-storage-rubicon-ref-cas"
gmail_thread: "1a209aab222372c5"
---

## Summary

A breakdown of GitHub's Project Rubicon, the new Git storage architecture built so thousands of agents can push to one repository. Because Git objects are immutable and content-addressed, pack files can be written in parallel to blob storage with no coordination; only reference updates need ordering, so they go through a small quorum-replicated compare-and-swap log (Ref-CAS). In testing it handled 7,200 pushes per second from 5,000 concurrent agents with flat read latency.

## Key takeaways

- Before scaling a consensus system, measure how many bytes of each write actually need agreement; moving packs out of the consensus path gave about two orders of magnitude.
- Write order is the safety property: upload the pack first, then commit the pointer, so a ref never points at non-durable data; a crash leaves only an orphan for GC.
- Reads start with a version check (the repo version is the LSN of its latest commit); an unchanged repo is served from cache after one comparison.
- Object-store conditional writes work as a coordinator up to a few hundred contended writes per second per key; sharding into segment blobs raised write throughput but made reads as slow as the slowest segment.
- Compaction runs on a separate fleet with leases per shard and tiered merging, essentially an LSM tree with packs as SSTables and Ref-CAS as the manifest log.
- The bottleneck moves rather than disappears: per-ref CAS means main still serialises, so the merge queue, CI and review become the limit for agent-heavy teams.
- A push that loses its compare-and-swap has already uploaded its pack, so a heavily contended ref produces orphaned packs for GC at the rate it rejects pushes; the author argues that is cheaper than holding a lock across the upload.

## Links

- [Inside GitHub's new Git storage architecture](https://github.blog/engineering/architecture-optimization/inside-githubs-new-git-storage-architecture/) — GitHub Engineering's own post (the issue's source) on the design that lets thousands of agents push to one repository: Git objects live in Azure Blob Storage, references go through a dedicated replicated log service, and compaction runs on separate background nodes. It reports internal tests of 5,000 concurrent agents and 7,200 pushes per second to one repo and says the system is in limited private preview.

## Packages and tools

- [Git](https://git-scm.com/) — Distributed version control system; its immutable, content-addressed objects are what let packs be written in parallel without coordination · area: devops-infra
- [Azure Blob Storage](https://azure.microsoft.com/en-us/products/storage/blobs) — Microsoft's object store; Rubicon writes pack files to it in parallel, and its conditional writes were tried, then outgrown, as the reference coordinator · area: devops-infra
- [Amazon S3](https://aws.amazon.com/s3/) — AWS object storage, named alongside Blob Storage as a store whose conditional writes can coordinate up to a few hundred contended writes per second per key · area: devops-infra

## Worth learning next

- Quorum-replicated logs and per-key compare-and-swap (Raft basics, LSNs).
- S3 conditional writes as a lightweight coordination primitive and where it stops scaling.
- LSM trees and size-tiered compaction.

## Source

- Issue on the web: https://read.bytesizeddesign.com/p/github-git-storage-rubicon-ref-cas
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a209aab222372c5)
