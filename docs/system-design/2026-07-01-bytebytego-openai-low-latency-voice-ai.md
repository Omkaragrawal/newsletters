---
title: "How OpenAI Delivers Low-Latency Voice AI for 900M Users"
source: "ByteByteGo"
date: 2026-07-01
topic: system-design
tags: [webrtc, low-latency, kubernetes, udp, go, case-study]
link: "https://blog.bytebytego.com/p/how-openai-delivers-low-latency-voice"
gmail_thread: "19f1e53071d7fdcc"
---

## Summary

A walkthrough of how OpenAI runs WebRTC voice (ChatGPT voice and the Realtime API) for about 900 million weekly users on Kubernetes. WebRTC assumes stable server IPs and ports while Kubernetes treats pods as disposable, so OpenAI split its original single Go/Pion service into a stateless edge relay that only routes packets and a stateful transceiver that owns ICE, DTLS, SRTP and the session. The key trick is encoding routing hints in the ICE username fragment (ufrag), which OpenAI generates during signaling, so the relay can route a session's very first packet without a lookup. The post covers Global Relay, geo-steered signaling via Cloudflare, the Go socket optimisations, and the trade-offs.

## Key takeaways

- Voice AI needs a continuous audio stream (not an upload after the user stops) so the model can transcribe and reason while the user speaks; latency must stay low and stable or it degrades into push-to-talk.
- Two WebRTC-on-Kubernetes problems: one UDP port per session means tens of thousands of public ports (load balancer, firewall and autoscaling pain), and ICE/DTLS are stateful, so every packet of a session must reach the same process.
- Split routing from protocol termination: a thin relay reads just enough of each packet to pick a destination and forwards it still encrypted; the transceiver behind it does the handshakes and media crypto, and backend model services stay ordinary services.
- Route the first packet using data the protocol already carries: the server-side ufrag is echoed in the client's first STUN binding request, so embedding a routing hint there avoids a database lookup on the hot path and avoids an extra internal hop.
- The relay's state is a small in-memory map of source address to transceiver, backed by Redis so a restarted relay recovers quickly; if lost, the next STUN packet rebuilds it from the ufrag ("stateless" in spirit only).
- SFUs suit multiparty calls but add overhead for 1:1 user-to-model sessions; TURN adds setup round-trips and is hard to migrate, so both were rejected.
- Plain userspace Go was enough, no kernel bypass: `SO_REUSEPORT` to spread one UDP port across workers, `runtime.LockOSThread` to pin reader goroutines for cache locality, and preallocated buffers with minimal copying to keep GC pressure low.
- Clients see one stable relay VIP and port (for example 3478) for the whole session; geo-steered signaling plus nearby relay ingress points shorten both the setup round-trip and the media path.
- Trade-offs: the design assumes 1:1 sessions (multiparty would need rework), it is custom infrastructure to maintain, and the ufrag trick needs control of both ends of signaling.

## Links

- [Delivering low-latency voice AI at scale](https://openai.com/index/delivering-low-latency-voice-ai-at-scale) — OpenAI's engineering post that this article is based on: the relay/transceiver split, ufrag-based routing, Global Relay and the Go implementation. (not read: fetch limit)

## Packages and tools

- [Pion](https://github.com/pion/webrtc) — Pure Go WebRTC implementation that OpenAI's transceiver is built on. · area: http-networking
- [Redis](https://redis.io/) — Caches the relay's source-to-transceiver mapping for fast recovery after restarts. · area: databases-orms
- [Kubernetes](https://kubernetes.io/) — Runs the relay and transceiver fleets. · area: devops-infra
- [Cloudflare](https://www.cloudflare.com/) — Geo and proximity steering for signaling requests. · area: http-networking

## Worth learning next

- WebRTC building blocks (ICE, STUN, TURN, DTLS, SRTP) and how NAT traversal works.
- Running UDP and long-lived stateful connections on Kubernetes: session affinity, `SO_REUSEPORT`, and routing on protocol fields instead of lookups (the same idea applies to WebSocket gateways in Node.js).
- When to use an SFU vs a point-to-point media server for real-time features.

## Source

- Issue on the web: https://blog.bytebytego.com/p/how-openai-delivers-low-latency-voice
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19f1e53071d7fdcc)
