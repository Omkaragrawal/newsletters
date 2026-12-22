---
title: "Day 73: DTLS/SRTP - Encrypting Voice Without Trusting a Certificate Authority"
source: "Build Discord With Java"
date: 2026-09-25
topic: security
tags: [webrtc, tls, cryptography, real-time]
link: "https://javatsc.substack.com/p/day-73-dtlssrtp-encrypting-voice"
gmail_thread: "1a0d63db525d9f23"
---

## Summary

A lesson in the "build Discord in Java" course on encrypting voice media with DTLS-SRTP, the WebRTC model. It explains why ordinary TCP TLS is the wrong tool for RTP over UDP, how WebRTC trusts a throwaway self-signed certificate through the fingerprint carried in signalling rather than through a CA, and two implementation traps with Java's `SSLEngine`. Free preview only: the email stops before the architecture section.

## Key takeaways

- WebRTC's DTLS certificate is self-signed and per call; trust comes from matching its SHA-256 fingerprint against the one in the SDP offer/answer sent over the (TLS-protected) signalling channel. Skip that check and you have encryption to an unauthenticated party.
- Voice cannot use TCP TLS: a retransmitted audio packet arriving 200 ms late is worse than a lost one, so DTLS runs over UDP.
- DTLS cannot rely on the transport for retransmission or ordering; the application driving the handshake must detect loss and resend, or handshakes pass on localhost and fail under real packet loss.
- Size `SSLEngine` buffers from `getSession().getPacketBufferSize()` (about 16.7 KB on the author's JDK); a hardcoded 4 KB buffer made `wrap()` return BUFFER_OVERFLOW forever with no exception.

## Links

- [Day 73: DTLS/SRTP](https://javatsc.substack.com/p/day-73-dtlssrtp-encrypting-voice) — The lesson itself (paywalled after the failure-mode section).

## Worth learning next

- How Node.js WebRTC stacks (for example `werift` or mediasoup) handle DTLS fingerprints and SRTP keying.
- Datagram protocols vs stream protocols: what QUIC borrows from both.

## Source

- Issue on the web: https://javatsc.substack.com/p/day-73-dtlssrtp-encrypting-voice
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0d63db525d9f23)
