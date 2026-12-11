---
title: "GitHub Rebuilt Git Storage Around One Idea: Only the Pointer Needs Consensus"
source: "Byte-Sized Design"
date: 2026-11-23
topic: system-design
tags: [consensus, object-storage, compare-and-swap, case-study, lsm-tree]
link: "https://read.bytesizeddesign.com/p/github-git-storage-rubicon-ref-cas"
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

## Worth learning next

- Quorum-replicated logs and per-key compare-and-swap (Raft basics, LSNs).
- S3 conditional writes as a lightweight coordination primitive and where it stops scaling.
- LSM trees and size-tiered compaction.
