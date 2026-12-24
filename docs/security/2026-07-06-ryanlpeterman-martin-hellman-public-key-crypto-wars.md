---
title: "Turing Award Winner: NSA, Public Key Cryptography, Crypto Wars | Martin Hellman"
source: "The Peterman Pod"
date: 2026-07-06
topic: security
tags: [cryptography, public-key-cryptography, diffie-hellman, history, podcast]
link: "https://www.developing.dev/p/turing-award-winner-nsa-public-key"
gmail_thread: "19f3791e2a7d39ba"
---

## Summary

Ryan Peterman interviews Martin Hellman, co-inventor of Diffie-Hellman key exchange, with a full transcript. Hellman tells how the NSA claimed his publications broke arms-export rules (ITAR) in 1977, why he and Whit Diffie fought DES's 56-bit key, and how public-key cryptography came together with Ralph Merkle's independent work. He explains key exchange with a strongbox-and-two-locks analogy, separates key exchange from digital signatures, recounts losing the patent fight to RSA because of badly drafted claims, describes three "crypto wars" (publication rights and DES key size, the 1990s Clipper Chip key-escrow fight, and a later round), and closes with thoughts on why inventions cluster in time and career advice.

## Key takeaways

- Diffie-Hellman in one picture: put a message in a box with your lock, the other side adds their lock, you remove yours, they remove theirs; it works only because the operations commute, which is why the maths uses exponentiation in a group where order doesn't matter.
- Key exchange and digital signatures are different tools: GCHQ may have had the privacy half first, but signatures (what lets a phone verify a software update with a public key that can't forge new ones) came from the public work.
- Key escrow failed on practical questions the policy debate glossed over, such as who holds the master keys when the two parties are in different countries; the 1990s Clipper Chip effort never answered them.
- Key size is a moving target: in 1976 Diffie and Hellman estimated DES's 56-bit key could be brute-forced for about $10,000, with Moore's law erasing any order-of-magnitude error within five years; AES now starts at 128 bits.
- In patents only the claims matter: a poorly drafted public-key patent (written by a law intern) failed to cover RSA, which later sold for $250 million.
- Security rests on one-way functions (easy to compute, hard to invert), tying cryptography to the P vs NP question of whether easy-to-check problems can be hard to solve.

## Links

- Episode video and audio (YouTube, Spotify, Apple Podcasts) and the background links on Martin Hellman and Diffie-Hellman key exchange; the email has only tracking redirects for these. (not read: link not resolved)

## Worth learning next

- Work through Diffie-Hellman modular arithmetic by hand, then see how Node's `crypto.createECDH` and TLS 1.3's ECDHE use the same idea.
- Read up on the difference between key exchange, encryption and signatures in TLS certificates and webhook signing.

## Source

- Issue on the web: https://www.developing.dev/p/turing-award-winner-nsa-public-key
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19f3791e2a7d39ba)
