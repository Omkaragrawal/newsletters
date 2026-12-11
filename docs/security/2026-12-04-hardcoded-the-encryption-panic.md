---
title: "The encryption panic"
source: "Hard Coded"
date: 2026-12-04
topic: security
tags: [post-quantum-cryptography, cryptography, tls, security-news]
link: ""
---

## Summary

A day-by-day recap of a week in which reports of AI-assisted cryptanalysis led to government and industry warnings about public-key cryptography. As reported, published research against the NIST post-quantum lattice standards was impractical, yet US agencies and nine major tech companies jointly urged organisations to speed up migration to NIST post-quantum cryptography (PQC). The author's conclusion is that the exact date of "Q-Day" matters less now; teams should start migrating.

## Key takeaways

- Reported research on attacks against ML-KEM and ML-DSA applies only to key sizes far larger than those used in practice and needs huge quantum computation; cryptographers called its scale "galactic".
- CISA, the NSA and ONCD said that undisclosed AI-lab discoveries affect some cryptography in use but are not an immediate, widespread threat. They still urged a fast upgrade, and the NSA asked for faster PQC adoption for national security systems.
- Major cloud and platform vendors jointly backed moving to the NIST PQC standards as soon as possible; one CEO's advice was to assume anything using RSA or elliptic-curve cryptography is affected.
- Google says Chrome will stop trusting certification authority keys that use ECDSA P-256 from March 15, 2027.
- "Harvest now, decrypt later" attacks on stored encrypted data are expected to accelerate, so long-lived sensitive data is most at risk.

## Worth learning next

- Inventory where your services use RSA or ECDSA/ECDH (TLS certificates, JWT signing, KMS keys, SSH) and track PQC and hybrid key-exchange support in Node.js, OpenSSL and AWS services.
- Learn how hybrid TLS key exchange (e.g. X25519 with ML-KEM) works and how to enable it at load balancers and CDNs.
