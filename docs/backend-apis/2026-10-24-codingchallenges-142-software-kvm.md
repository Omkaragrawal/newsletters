---
title: "Coding Challenge #142 - Software KVM"
source: "Coding Challenges"
date: 2026-10-24
topic: backend-apis
tags: [coding-challenge, networking, heartbeats, protocol-design]
link: "https://codingchallenges.substack.com/p/coding-challenge-142-software-kvm"
gmail_thread: "1a16cefc3c1e2054"
---

## Summary

This week's challenge is to build a software KVM switch, a simplified Barrier, that lets one keyboard and mouse control several computers over the network. You implement Barrier's real binary wire protocol, so your server and client can be tested against the unmodified Barrier programs at every step. The server captures input, tracks which screen is active, detects when the cursor crosses a configured screen edge and forwards input, clipboard and status messages to the client in control. The final steps add the client side so two copies of your own build can run end to end. A sponsored Hacktoberfest event sits in the middle of the email.

## Key takeaways

- Start with a versioned handshake (Hello and HelloBack on TCP port 24800) and reject incompatible versions explicitly with an error message before closing.
- Validate configuration up front: a layout that references an unknown screen should give a clear error, not a crash.
- Edge handoff is a lookup in a neighbour graph; with no neighbour configured the cursor simply stops at the edge.
- Switch from absolute coordinates to relative deltas once control enters a client, which cuts traffic and avoids jumps.
- Liveness: send a keep-alive every 3 seconds, drop peers silent for 9 seconds, and send an explicit goodbye on deliberate shutdown.
- Capture reference traffic between two real implementations (Wireshark or tcpdump) and diff your messages against it to debug a binary protocol.
- Barrier's release page now says the project is no longer maintained, so treat it as a protocol reference and test peer rather than a tool to depend on.

## Links

- [Barrier](https://github.com/debauchee/barrier) — The open-source software KVM that the challenge clones, forked from the Synergy 1.9 codebase; the repo holds `src/lib/barrier/protocol_types.h` with the message codes you implement.
- [Barrier releases](https://github.com/debauchee/barrier/releases) — Download page for the real Barrier client used as the test peer; the latest release is v2.4.0 and the page now warns that Barrier is no longer maintained.
- [Coding Challenges Shared Solutions](https://github.com/CodingChallengesFYI/SharedSolutions) — Community GitHub repo where readers add links to their solutions; its Solutions folder has one markdown page per challenge (wc, JSON parser, Redis server, grep and more), and new entries come in by pull request.

## Packages and tools

- [Barrier](https://github.com/debauchee/barrier) — Open-source software KVM switch (one keyboard and mouse across several computers) whose wire protocol the challenge implements; no longer maintained · area: utilities
- [Wireshark](https://www.wireshark.org/) — Graphical packet analyser, suggested for capturing reference traffic between two real Barrier instances · area: http-networking
- [tcpdump](https://www.tcpdump.org/) — Command-line packet capture tool, the lighter alternative for the same reference captures · area: http-networking

## Worth learning next

- Framing and parsing binary protocols over TCP streams in Node.js (net module, Buffer handling)
- Heartbeat and timeout design for long-lived connections such as WebSockets
- Protocol versioning and compatibility negotiation between clients and servers

## Source

- Issue on the web: https://codingchallenges.substack.com/p/coding-challenge-142-software-kvm
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a16cefc3c1e2054)
