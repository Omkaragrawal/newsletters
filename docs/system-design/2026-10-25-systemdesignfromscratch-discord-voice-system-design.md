---
title: "Discord System Design: Handling Millions of Concurrent Voice Users"
source: "System Design From Scratch"
date: 2026-10-25
topic: system-design
tags: [case-study, websockets, service-discovery, etcd, fault-tolerance]
link: "https://systemdesignfromscratch.org/p/discord-system-design-handling-millions"
---

## Summary

The post walks through how Discord's voice channels are served. Discord chose a client-server design over peer-to-peer for scalability, IP privacy and DDoS protection, and central moderation, and built a custom client on top of WebRTC that trims session negotiation and skips ICE because every client talks to Discord's relay servers. On the backend, Elixir services split the gateway (persistent WebSockets), guild state and voice server allocation, and voice servers that relay media through a selective forwarding unit. Voice server health and load live in etcd, which drives assignment and failover.

## Key takeaways

- Peer-to-peer gets expensive as group size grows; routing media through servers also hides user IPs and allows central moderation.
- Using a lower-level WebRTC API cut negotiation metadata from about 10 KB to about 1 KB, and periodic pings keep firewall ports open instead of ICE.
- Media is encrypted with SRTP using DTLS-negotiated keys, and silence suppression sends no audio during quiet periods.
- All voice channels of a guild go to the same voice server, chosen as the least-loaded server registered in etcd when the first participant joins.
- A voice server has a signalling part (stream IDs, keys, speaking indicators) and an SFU that forwards streams without decoding and adapts bandwidth from receiver feedback.
- On SFU crash the signalling part restarts it and rebuilds state; on node failure or DDoS the node leaves etcd, the guild gets a new server, voice states are pushed to it and clients reconnect.

## Worth learning next

- Selective forwarding units versus mixing servers for real-time media
- Using etcd or Consul for service discovery and least-loaded assignment in Kubernetes
- Designing reconnect and state-handoff flows for persistent WebSocket connections in Node.js
