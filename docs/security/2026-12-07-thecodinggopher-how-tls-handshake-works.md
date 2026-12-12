---
title: "How the TLS Handshake Actually Works"
source: "The Coding Gopher"
date: 2026-12-07
topic: security
tags: [tls, https, cryptography, networking]
link: "https://thecodinggopher.substack.com/p/how-the-tls-handshake-works"
gmail_thread: "1a24d28c86d5fdd6"
---

## Summary

Walks through the TLS 1.3 handshake message by message: how client and server agree on a symmetric key with ephemeral ECDHE, how certificates and CertificateVerify authenticate the server, and why the whole thing costs only one round trip. It ends with session resumption, 0-RTT caveats and practical debugging commands.

## Key takeaways

- TLS provides confidentiality, integrity and authentication; bulk data uses symmetric ciphers (AES-GCM, ChaCha20-Poly1305), and the handshake exists only to agree on that key safely.
- TLS 1.3 sends a key share (usually X25519) in ClientHello alongside SNI and ALPN, so the handshake needs one round trip instead of TLS 1.2's two; everything after ServerHello is encrypted.
- Ephemeral ECDHE gives forward secrecy: recorded traffic stays safe even if the server's long-term key leaks later. TLS 1.3 removed RSA key exchange.
- Certificate chain proves who owns the key (leaf -> intermediate -> root in trust store; hostname must match a SAN; wildcards cover one level). CertificateVerify proves the server holds the private key for this connection; Finished MACs over the transcript detect tampering.
- Public certificate lifetimes are shrinking (200 days max from March 2026, heading to 47 days by 2029), so automate renewal with ACME.
- 0-RTT early data can be replayed; accept it only for idempotent requests like GET.
- Debug with `openssl s_client -connect host:443 -servername host -tls1_3` or `curl -vI`; "unable to get local issuer certificate" usually means a missing intermediate.

## Links

- [How the TLS Handshake Actually Works](https://thecodinggopher.substack.com/p/how-the-tls-handshake-works) — The post itself; it has no outbound content links. It goes message by message through the TLS 1.3 handshake (ClientHello key share, ServerHello, certificate, CertificateVerify, Finished), explains forward secrecy and why it takes one round trip, and ends with resumption, 0-RTT replay risk and debugging commands.

## Packages and tools

- [OpenSSL](https://www.openssl.org/) — TLS toolkit; the post uses `openssl s_client -connect host:443 -servername host -tls1_3` to inspect the negotiated version, cipher and certificate chain. · area: security
- [curl](https://curl.se/) — HTTP client; `curl -vI` shows the handshake in verbose output. · area: cli-terminal

## Worth learning next

- TLS termination choices on AWS (ALB, CloudFront, NGINX) and mTLS between services.
- Node.js `tls`/`https` agent options, keepalive and connection reuse to cut handshake cost.

## Source

- Issue on the web: https://thecodinggopher.substack.com/p/how-the-tls-handshake-works
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a24d28c86d5fdd6)
