---
title: "Post-Quantum TLS: Rolling Out PQC Without Breaking Your Latency Budget"
source: "The Backend Developers"
date: 2026-10-22
topic: security
tags: [post-quantum-cryptography, tls, latency, quic, fallbacks, observability]
link: "https://thebackenddevelopers.substack.com/p/post-quantum-tls-rolling-out-pqc"
gmail_thread: "1a160f4b8156e944"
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

## Links

- [ML-KEM vs X25519 TLS 1.3: 52% Adoption, +1.5ms 2026](https://shattered.io/ml-kem-vs-x25519-tls-1-3-2026/) — Source for the headline numbers: about half of HTTPS traffic now uses hybrid ML-KEM and the CPU cost is roughly 1.5 ms per handshake. (summary from the article)
- [How ML-KEM performs in real TLS handshakes](https://redsift.com/blog/post-quantum-mlkem-performance) — Red Sift measures ML-KEM in live TLS 1.3 handshakes: CPU time barely changes, but hybrid X25519MLKEM768 adds about 2.2 KB per handshake. Pure ML-KEM-1024 costs an extra round trip because clients do not send that key share by default.
- [The State of Post-Quantum Cryptography in 2026](https://quantumsequrity.com/blog/pqc-state-2026) — An overview of PQC adoption in 2026, cited for background. (summary from the article)
- [RFC 9954: Hybrid Key Exchange in TLS 1.3](https://www.rfc-editor.org/info/rfc9954/) — An informational IETF document from July 2026 describing hybrid key exchange for TLS 1.3. Each classical plus post-quantum pairing is negotiated as one named group, the key shares are concatenated, and both shared secrets feed the key schedule so the connection holds if either algorithm survives.
- [Recommendations for Post-Quantum TLS Migration](https://www.digicert.com/articles/pqc/recommendations-for-post-quantum-tls-migration) — A CA's migration guidance, cited for rollout and certificate planning advice. (summary from the article)
- [Post Quantum TLS: What Hybrid Key Exchange Actually Changes](https://dev.to/michaelcarter09/post-quantum-tls-what-hybrid-key-exchange-actually-changes-4h9b) — Explains what changes on the wire with hybrid key shares, cited for the handshake-size discussion. (summary from the article)
- [Hybrid Post-Quantum Certificates: Why Your First PQC Migration](https://evertrust.io/blog/hybrid-post-quantum-certificates/) — Cited for the size cost of ML-DSA and hybrid certificate chains. (summary from the article)
- [X25519 vs P-256: Hybrid Post-Quantum TLS Compared](https://shattered.io/x25519-vs-p-256-2026/) — Compares the two classical curves used in hybrid groups, cited for performance figures. (summary from the article)
- [A performance evaluation framework for post-quantum TLS](https://www.sciencedirect.com/science/article/pii/S0167739X25003577) — A journal paper proposing a way to benchmark PQ TLS, cited for measurement methodology. (summary from the article)
- [2026 State of PQC on the Web](https://www.f5.com/labs/articles/2026-state-of-pqc-on-the-web) — F5 Labs finds that 54% of the top million sites support post-quantum key exchange, mostly because CDNs such as Cloudflare switch it on by default; without Cloudflare-hosted sites the figure drops to about 22%. Government, telecom and utilities lag, and legacy TLS, long certificate lifetimes and large PQ certificates slow full migration.
- [Comparative analysis of post-quantum handshake performance in QUIC and TLS](https://www.sciencedirect.com/science/article/pii/S1389128625009223) — A paper comparing PQ handshakes over QUIC and TCP, cited for the per-transport cost figures. (summary from the article)
- [Post-Quantum Cryptography on ESP32](https://developer.espressif.com/blog/2026/10/esp32-post-quantum-cryptography/) — Espressif's post on running PQC on ESP32 chips, cited for constrained-device costs. (summary from the article)
- [TLS Handshake Performance with PQC: Real-World Numbers](https://quantumsecuritydefence.com/quantum-news/tls-handshake-performance-pqc-real-world/) — Real-world handshake latency figures with PQC enabled. (summary from the article)
- [Post-Quantum Cryptography Setup: 12 Steps, 70 Min 2026](https://tech-insider.org/ca/post-quantum-cryptography-setup-2026/) — A step-by-step setup guide, cited for practical configuration. (summary from the article)
- [Post-Quantum Cryptography (PQC) and Network Connectivity](https://postquantum.com/post-quantum/pqc-network-impacts/) — Covers how post-quantum handshakes affect network connectivity, the theme behind the article's middlebox warnings. (summary from the article)

## Packages and tools

- [OpenSSL](https://www.openssl.org/) — TLS library; version 3.5 and later support the hybrid X25519MLKEM768 group. · area: security
- [BoringSSL](https://boringssl.googlesource.com/boringssl/) — Google's OpenSSL fork, which also supports hybrid post-quantum key exchange. · area: security
- [cryptography](https://pypi.org/project/cryptography/) — Python cryptography library mentioned in the article's examples. · area: security
- [liboqs](https://github.com/open-quantum-safe/liboqs) — Open Quantum Safe C library of post-quantum algorithms, mentioned for experimenting with PQ primitives. · area: security
- [Wireshark](https://www.wireshark.org/) — Packet analyser, suggested for checking the negotiated group and handshake size in real captures. · area: http-networking
- [Chromium](https://www.chromium.org/) — Browser engine that enables hybrid PQ key exchange by default, driving client-side adoption. · area: frontend-ui

## Worth learning next

- Checking the negotiated TLS group in Node.js (`tlsSocket.getEphemeralKeyInfo()`, Node's OpenSSL version) and on an AWS ALB/CloudFront security policy.
- How TCP initial congestion window and MTU affect handshake round trips.

## Source

- Issue on the web: https://thebackenddevelopers.substack.com/p/post-quantum-tls-rolling-out-pqc
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a160f4b8156e944)
