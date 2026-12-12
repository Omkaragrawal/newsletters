---
title: "Viewstamped Replication: The Older Cousin Hiding Inside Raft"
source: "System Design Primer"
date: 2026-11-17
topic: system-design
tags: [consensus, replication, raft, viewstamped-replication, distributed-systems]
link: "https://systemdesignprimer.substack.com/p/viewstamped-replication-the-older"
gmail_thread: "1a1e8a15e13ae4c6"
---

## Summary

Introduces Viewstamped Replication (1988) as the older sibling of Raft (2014). Both are leader-based consensus protocols that make a majority hold each write and survive the leader dying; they differ mainly in what happens right after the leader dies (Raft puts complexity in elections, VR in view changes). The email covers why async replication loses acknowledged writes and how VR's normal-case write path works, before it is cut off.

## Key takeaways

- Asynchronous replication has a loss window: writes acknowledged before reaching replicas die with the primary.
- Acknowledge only after a majority holds the write; 2f+1 replicas tolerate f failures, and any two majorities overlap so a new primary always sees the write.
- A VR "view" is an era of leadership; the primary is deterministic (`view mod N`), so there is no vote-counting election.
- Normal path: primary assigns an op number, sends Prepare, backups append strictly in order and reply PrepareOK; with f PrepareOKs plus itself the primary commits and replies.
- The (view number, op number) pair is the "viewstamp" that orders operations and ties them to a leadership era; numbered eras prevent split brain.
- A useful lens for any consensus system: ask what happens in the first second after the leader dies.

## Links

- [Viewstamped Replication: The Older Cousin Hiding Inside Raft](https://systemdesignprimer.substack.com/p/viewstamped-replication-the-older) — The post itself, which has no outbound links. The free part explains the async replication loss window, majority acknowledgement, and VR's Prepare/PrepareOK path and viewstamps, stopping partway through how VR picks a primary without an election.

## Worth learning next

- Raft leader election and log matching, and how etcd uses it under Kubernetes.
- Kafka's KRaft controller quorum and how it replaced ZooKeeper.

## Source

- Issue on the web: https://systemdesignprimer.substack.com/p/viewstamped-replication-the-older
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a1e8a15e13ae4c6)
