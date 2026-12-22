---
title: "Post-Quantum TLS: The Backend's Looming Key Exchange"
source: "The Backend Developers"
date: 2026-10-07
topic: security
tags: [tls, cryptography, post-quantum, key-exchange]
link: "https://thebackenddevelopers.substack.com/p/post-quantum-tls-the-backends-looming"
gmail_thread: "1a112afdf95a0523"
---

## Summary

An explainer on why the ephemeral key exchange in every TLS handshake (ECDHE over X25519 or P-256) needs a post-quantum replacement, and how the industry is doing it with hybrid X25519 + ML-KEM-768. It walks through the NIST standards from August 2024 (FIPS 203/204/205), the harvest-now-decrypt-later threat, Python code for an ML-KEM encapsulation and a hybrid HKDF-combined key, and which TLS libraries ship support. The author openly says their research for current 2026 migration numbers came back empty, so the piece sticks to what was settled by 2024.

## Key takeaways

- Harvest-now-decrypt-later makes this urgent today: traffic recorded now can be decrypted once a large quantum computer exists, so data that must stay secret for years is already exposed.
- ML-KEM (FIPS 203, formerly Kyber) replaces the key-exchange step; ML-DSA (FIPS 204) and SLH-DSA (FIPS 205) replace signatures. ML-KEM is a KEM: the client encapsulates a secret with the server's public key instead of doing Diffie-Hellman.
- Hybrid key exchange runs X25519 and ML-KEM-768 together and feeds both secrets through HKDF, so an attacker must break both; it is negotiated as one TLS 1.3 `supported_groups` codepoint (X25519MLKEM768) with fallback to plain X25519.
- The migration is an addition, not a rewrite, but interop and fallback bugs (malformed key shares, timing differences) across OpenSSL, BoringSSL, AWS-LC and s2n-tls are the real work.
- Monday plan: inventory every TLS termination point (nginx, Envoy, load balancers, Kafka listeners), stand up an oqs-provider test endpoint, and verify classical clients degrade cleanly.

## Links

- [Post-Quantum TLS: The Backend's Looming Key Exchange](https://thebackenddevelopers.substack.com/p/post-quantum-tls-the-backends-looming) — The post itself; its footnotes cite NIST's 2024 standards and the Open Quantum Safe project by name but carry no outbound links.

## Packages and tools

- [liboqs-python (oqs)](https://github.com/open-quantum-safe/liboqs-python) — Python bindings for liboqs used in the post to run ML-KEM-768 encapsulation and decapsulation. · area: security
- [oqs-provider](https://github.com/open-quantum-safe/oqs-provider) — OpenSSL 3 provider that adds post-quantum and hybrid groups without recompiling OpenSSL. · area: security
- [cryptography](https://cryptography.io/) — Python library used for the X25519 exchange and HKDF that combine into the hybrid session key. · area: security
- [AWS-LC](https://github.com/aws/aws-lc) — Amazon's OpenSSL fork with hybrid ML-KEM key exchange work. · area: security
- [s2n-tls](https://github.com/aws/s2n-tls) — AWS's audited TLS implementation, an early shipper of hybrid handshakes. · area: security
- [BoringSSL](https://boringssl.googlesource.com/boringssl/) — Google's OpenSSL fork behind Chrome, with hybrid ML-KEM support. · area: security

## Worth learning next

- How TLS 1.3 negotiates groups and key shares, and how to check what your Node.js, nginx or ALB endpoints offer.
- Post-quantum options for AWS endpoints (ALB, CloudFront, KMS) and for Kafka listeners.

## Source

- Issue on the web: https://thebackenddevelopers.substack.com/p/post-quantum-tls-the-backends-looming
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a112afdf95a0523)
