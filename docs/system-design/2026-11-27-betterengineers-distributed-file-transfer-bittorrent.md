---
title: "System Design of Distributed File Transfer - BitTorrent"
source: "Better Engineers"
date: 2026-11-27
topic: system-design
tags: [peer-to-peer, bittorrent, distributed-systems, case-study]
link: "https://betterengineers.substack.com/p/distributed-file-transfer-bittorrent"
---

## Summary

A system design walkthrough of BitTorrent, framed around the flash-crowd problem where centralized distribution costs scale linearly with downloaders and fail exactly when a file becomes popular. BitTorrent flips this by making every downloader an uploader. The free part covers core concepts (peers, seeders, swarms, pieces, trackers, info hash), the .torrent data model, piece verification and the choke/interest state machine.

## Key takeaways

- Every peer uploads pieces as soon as it has verified them, so distribution capacity grows with popularity.
- Used beyond file sharing for pushing large binaries to thousands of servers (internal deployment tools at large companies), cutting rollout time from hours to minutes.
- Files are split into fixed-size pieces (256 KB-1 MB) with SHA-1 hashes in the torrent metadata; pieces are transferred as 16 KB blocks and shared only after hash verification.
- The info hash (SHA-1 of the info dictionary) uniquely identifies content and is the key for peer discovery via tracker or DHT.
- Trackers only handle discovery, never data; DHT later removed even that central dependency.
- Each connection tracks four bits (am_choking, am_interested, peer_choking, peer_interested); data flows only when unchoked and interested, which underpins upload incentives.

## Worth learning next

- Content-addressed storage and Merkle hashing, which also underpin Git and container image layers.
- Distributed hash tables (Kademlia) and consistent hashing.
- P2P image distribution for Kubernetes clusters (e.g. Dragonfly, Spegel).
