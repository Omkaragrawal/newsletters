---
title: "Post-Quantum Cryptography Migration: Hybrid TLS and Crypto-Agility for Backend Infrastructure"
source: "The Backend Developers"
date: 2026-09-21
topic: security
tags: [post-quantum-cryptography, tls, crypto-agility, mtls, key-management]
link: "https://thebackenddevelopers.substack.com/p/post-quantum-cryptography-migration-0c5"
gmail_thread: "1a0c51de7922bb29"
---

## Summary

The issue argues that "harvest now, decrypt later" makes post-quantum migration urgent for any backend data that must stay secret past about 2035, and that backends now lag browsers and CDNs, which already negotiate hybrid X25519MLKEM768 by default. It explains hybrid key exchange, why signatures are the harder migration, where to apply hybrid TLS (edge, east-west, every re-encrypted hop, data at rest), and crypto-agility as the architectural answer. It includes an illustrative Python hybrid-encryption example with liboqs and a seven-step migration plan.

## Key takeaways

- NIST finalised FIPS 203 (ML-KEM, key encapsulation), FIPS 204 (ML-DSA, signatures) and FIPS 205 (SLH-DSA, hash-based signatures) in August 2024, so "no standards yet" is no longer an excuse.
- Hybrid key exchange runs a classical exchange (X25519) and ML-KEM-768 in parallel and derives the session key from both, so an attacker must break both; the cost is about 2.2 KB extra per direction per handshake, with CPU cost similar to X25519.
- The big gap is service-to-service traffic: enable hybrid TLS in the service mesh, internal load balancers and database connections, and re-encrypt after every TLS termination point instead of plaintext hops inside the VPC.
- For Node.js backends the practical route is transport-level PQC on an OpenSSL 3.5-class stack that supports X25519MLKEM768, rather than application-level ML-KEM in JavaScript.
- Crypto-agility means algorithm choice is configuration: a policy layer per traffic class, keys centralised in a KMS/HSM, hybrid negotiation by default with logged downgrades, and translation proxies in front of systems that cannot be upgraded.
- Prioritise by confidentiality lifespan: long-lived secrets and backups first; check HSM firmware support and vendor PQC roadmaps early.
- The Python sample uses random bytes as a stand-in for the classical secret and is a sketch of the shape, not production crypto; use vetted libraries.

## Links

- References [1]-[15] — sources on harvest-now-decrypt-later risk to AI infrastructure, F5 on PQC standards and timelines, vendor PQC readiness, NIST's FIPS 203/204/205 announcement and ML-DSA explainers (not read: from issue text; the email had only redirect links).

## Packages and tools

- [liboqs](https://github.com/open-quantum-safe/liboqs) — Open Quantum Safe C library implementing the NIST PQC algorithms · area: security
- [liboqs-python](https://github.com/open-quantum-safe/liboqs-python) — Python bindings for liboqs used in the hybrid encryption example · area: security
- [PQClean](https://github.com/PQClean/PQClean) — Clean, tested reference implementations most PQC wrappers build on · area: security
- [QuantCrypt](https://pypi.org/project/quantcrypt/) — Python PQC library built on PQClean primitives · area: security
- [cryptography](https://pypi.org/project/cryptography/) — Python crypto library; its AESGCM encrypts the payload in the example · area: security
- [OpenSSL 3.5](https://www.openssl.org/) — TLS stack generation with X25519MLKEM768 support for Node, nginx and HAProxy · area: security
- [Envoy](https://www.envoyproxy.io/) — Service mesh proxy where east-west hybrid mTLS would be enabled · area: devops-infra
- [Istio](https://istio.io/) — Service mesh named for enabling mTLS everywhere · area: devops-infra

## Worth learning next

- Check which TLS key-exchange groups your Node.js services and databases negotiate today (OpenSSL version, `X25519MLKEM768` support).
- Inventory data by how long it must stay confidential and design KMS-backed key rotation with algorithm as a config value.

## Source

- Issue on the web: https://thebackenddevelopers.substack.com/p/post-quantum-cryptography-migration-0c5
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0c51de7922bb29)
