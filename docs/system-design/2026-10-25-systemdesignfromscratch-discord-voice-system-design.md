---
title: "Discord System Design: Handling Millions of Concurrent Voice Users"
source: "System Design From Scratch"
date: 2026-10-25
topic: system-design
tags: [case-study, websockets, service-discovery, etcd, fault-tolerance]
link: "https://systemdesignfromscratch.org/p/discord-system-design-handling-millions"
gmail_thread: "1a1729e0a30a0571"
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

## Links

- [WebRTC (Wikipedia)](https://en.wikipedia.org/wiki/WebRTC) — Overview of WebRTC as a free, open-source project giving browsers and mobile apps real-time audio and video over APIs, peer to peer and without plugins, standardised by the W3C and IETF.
- [etcd](https://etcd.io/) — Project site for the distributed, strongly consistent key-value store that survives network splits and leader failure and offers watches and key expiry; the article uses it as the service-discovery store for voice server health and load.

## Packages and tools

- [WebRTC](https://webrtc.org/) — Real-time media stack Discord builds on, using the lower-level webrtc::Call and transport APIs to shrink SDP and skip ICE. · area: http-networking
- [Elixir](https://elixir-lang.org/) — Language of Discord's gateway, guild and voice allocation backend services. · area: runtime
- [etcd](https://etcd.io/) — Distributed key-value store that tracks voice server health and load and drives assignment and failover. · area: devops-infra

## Worth learning next

- Selective forwarding units versus mixing servers for real-time media
- Using etcd or Consul for service discovery and least-loaded assignment in Kubernetes
- Designing reconnect and state-handoff flows for persistent WebSocket connections in Node.js

## Source

- Issue on the web: https://systemdesignfromscratch.org/p/discord-system-design-handling-millions
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a1729e0a30a0571)
