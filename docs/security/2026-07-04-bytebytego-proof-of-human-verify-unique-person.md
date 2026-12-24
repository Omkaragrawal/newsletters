---
title: "Proof of Human: How to Verify a Person Is Real and Unique"
source: "ByteByteGo"
date: 2026-07-04
topic: security
tags: [identity, bot-detection, privacy, multi-party-computation, zero-knowledge-proofs, ai-agents]
link: "https://blog.bytebytego.com/p/proof-of-human-how-to-verify-a-person"
gmail_thread: "19f2dc7ed4190beb"
---

## Summary

ByteByteGo explains why rate limits, CAPTCHAs, phone checks and device fingerprints all fail against bots (each is a cheap-to-buy proxy for a unique person) and why authentication like passkeys or SSO doesn't help either (it answers "is this the same user", not "has this person already been verified elsewhere"). Using World ID from Tools for Humanity as the worked example, it breaks a proof-of-human system into five pillars: uniqueness, anonymity, recovery, verification and delegation to AI agents. Each pillar is mapped to a concrete technique: iris capture on trusted hardware, secret-shared multi-party computation for duplicate checks, an account registry with rotatable keys, scoped nullifiers made by OPRF nodes, and agent registration with per-human quotas.

## Key takeaways

- Uniqueness is one-to-many matching, not one-to-one: a one-in-a-million false-match rate checked against a billion people gives about a thousand false matches per query, so billion-scale uniqueness needs roughly one in a hundred billion, which rules out most consumer biometrics.
- Anonymity comes from secret sharing: the iris-derived code is split into three random-looking shares held by independent parties in different jurisdictions, who jointly compute "does this match anyone enrolled?" without any party ever holding the whole code.
- Recovery treats the verified human as an account in a public registry that lists authorised authenticator public keys (phone, browser extension, hardware key); keys can be added, revoked and rotated, and recovery agents re-verify the person to register new keys.
- Scoped nullifiers let a service enforce one-per-human without tracking: a value derived from credential + service id + action is stable for repeats of the same action but unlinkable across actions and services; OPRF nodes compute it on blinded input so neither user nor a single server controls it.
- Delegation: an AI agent registers against a human's credential so services can admit "human-backed" agents, with the agent's use counted against that human's quota (World's AgentKit defaults to three uses per human per service).
- Open problems: hardware decentralisation, unlinkability under pressure from large actors, per-human caps at agent scale, and the bootstrap loop of needing users and apps to adopt together.

## Links

### References and further reading

- [World: the real human network](https://world.org/liftoff) — Landing page for World ID, the iris-based proof-of-personhood system, along with World App and integrations with consumer services.
- [World ID IDKit integration docs](https://docs.world.org/world-id/idkit/integrate) — Developer guide for adding World ID verification to an app with the IDKit SDK, which wraps the zero-knowledge proof flow. (not read: fetch limit)
- [World AgentKit integration docs](https://docs.world.org/agents/agent-kit/integrate) — Developer guide for admitting human-backed AI agents registered in AgentBook, with per-human usage limits. (not read: fetch limit)
- [Private proof of human: critical infrastructure in a world with advanced AI](https://world.org/blog/engineering/private-proof-of-human) — World's case that privacy-preserving proof of human is needed as agents become indistinguishable from people, presenting World ID as an early, imperfect implementation.
- [Large-scale MPC: scaling private iris code uniqueness checks to millions of users](https://eprint.iacr.org/2024/705) — Paper on MPC protocols that check an iris code against a database while keeping both private, reporting over a thousandfold speedup on prior work and billions of comparisons per second on GPUs in a three-party setup.
- [Introducing World ID 4.0 (request for comments)](https://world.org/blog/engineering/introducing-world-id-4.0) — Replaces the single long-lived secret with a registry account holding multiple authenticators, key rotation and recovery agents, and enforces one-time nullifiers via a distributed OPRF network.

## Packages and tools

- [IDKit](https://docs.world.org/world-id/idkit/integrate) — SDK that wraps World ID's proof flow for apps that want one-per-human checks. · area: security
- [AgentKit](https://docs.world.org/agents/agent-kit/integrate) — SDK for services to admit AI agents backed by a verified human, with per-human quotas. · area: security

## Worth learning next

- Study nullifier design (scoped, deterministic, unlinkable identifiers) as a pattern for idempotent one-per-user actions without storing PII in your own backend.
- Read up on secret sharing and secure multi-party computation basics, then on OPRFs, to understand privacy-preserving matching.

## Source

- Issue on the web: https://blog.bytebytego.com/p/proof-of-human-how-to-verify-a-person
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19f2dc7ed4190beb)
