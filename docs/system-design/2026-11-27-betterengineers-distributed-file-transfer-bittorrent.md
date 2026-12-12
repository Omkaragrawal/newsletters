---
title: "System Design of Distributed File Transfer - BitTorrent"
source: "Better Engineers"
date: 2026-11-27
topic: system-design
tags: [peer-to-peer, bittorrent, distributed-systems, case-study]
link: "https://betterengineers.substack.com/p/distributed-file-transfer-bittorrent"
gmail_thread: "1a21d26ba9e8bc09"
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

## Links

- [System Design of Distributed File Transfer - BitTorrent](https://betterengineers.substack.com/p/distributed-file-transfer-bittorrent) — The post itself, which has no outbound references. The free part explains the flash-crowd problem of central distribution, the BitTorrent vocabulary (peers, seeders, swarms, pieces, trackers, info hash), piece verification and the choke/interest states; it stops just as the three peer discovery layers are introduced.

## Packages and tools

- [BitTorrent](https://www.bittorrent.org/) — Peer-to-peer file distribution protocol (specified in BEPs) where every downloader also uploads verified pieces; trackers and the DHT handle peer discovery. · area: http-networking
- [murder](https://github.com/lg/murder) — BitTorrent-based deploy tool from Twitter (built on the BitTornado library) that pushes large files to many servers at once; the post names Twitter's "murder" as an example of P2P deployment. · area: devops-infra

## Worth learning next

- Content-addressed storage and Merkle hashing, which also underpin Git and container image layers.
- Distributed hash tables (Kademlia) and consistent hashing.
- P2P image distribution for Kubernetes clusters (e.g. Dragonfly, Spegel).

## Source

- Issue on the web: https://betterengineers.substack.com/p/distributed-file-transfer-bittorrent
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a21d26ba9e8bc09)
