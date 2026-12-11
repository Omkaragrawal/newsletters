---
title: "Post-Quantum TLS: Rolling Out PQC Without Breaking Your Latency Budget"
source: "The Backend Developers"
date: 2026-10-22
topic: security
tags: [post-quantum-cryptography, tls, latency, quic, fallbacks, observability]
link: "https://thebackenddevelopers.substack.com/p/post-quantum-tls-rolling-out-pqc"
---

## Summary

A practical look at rolling out hybrid post-quantum key exchange (X25519MLKEM768) in TLS 1.3. The CPU cost of ML-KEM is small (about +1.5 ms per handshake, cheaper than classic ECDHE in some benchmarks); the real problem is handshake size, which grows roughly 30x with PQ key shares and ML-DSA certificate chains. Oversized ClientHellos break middleboxes and trigger silent fallbacks to classical crypto that cost up to 3x the normal handshake time. The piece argues for server-side PQ termination at the edge, fallback monitoring, and per-path measurement instead of single averages.

## Key takeaways

- Hybrid X25519MLKEM768 (RFC 9954) concatenates a classical and an ML-KEM-768 secret, so a connection stays safe if either holds; it is the only realistic production path today.
- Cloudflare reports around 52% of HTTPS traffic negotiating hybrid PQ, up from about 2% a year earlier; OpenSSL 3.5+ and BoringSSL support it.
- The bottleneck is bytes, not CPU: +1-3 KB per QUIC connection and up to 80-100 KB across a full handshake with PQ certificates, which adds round trips on lossy mobile links.
- Firewalls, load balancers and proxies that drop or mangle large ClientHellos cause a retry with classical-only suites; the connection "succeeds" slowly and with quantum-vulnerable crypto, so it is invisible unless you log the negotiated group.
- Browsers still lack WebCrypto support for ML-KEM/ML-DSA, so PQ is a server/edge concern: terminate at the edge and make edge-to-origin links PQ-enabled.
- Rollout plan: segment by network type (QUIC vs TCP, region, mobile), alert on fallback rate like a security incident, make sure middleboxes accept large handshakes, and validate with real traffic captures.

## Worth learning next

- Checking the negotiated TLS group in Node.js (`tlsSocket.getEphemeralKeyInfo()`, Node's OpenSSL version) and on an AWS ALB/CloudFront security policy.
- How TCP initial congestion window and MTU affect handshake round trips.
