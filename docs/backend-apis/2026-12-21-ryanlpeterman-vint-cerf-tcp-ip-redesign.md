---
title: "Internet Co-Creator: What He'd Change, Agent Swarms, Interplanetary Networks | Vint Cerf"
source: "The Peterman Pod"
date: 2026-12-21
topic: backend-apis
tags: [networking, protocols, quic, ipv6, agent-security]
link: "https://www.developing.dev/p/e080-vint-cerf"
gmail_thread: "1a298ecf43d5b3a8"
---

## Summary

A podcast interview (with full transcript) with Vint Cerf, co-creator of TCP/IP. He explains the design decisions he would revisit (security, address size, and binding TCP connections to IP addresses), how internet protocols get upgraded with no one in charge, why flat-fee pricing shaped the internet, what worries him about AI agents acting on the network, and the delay- and disruption-tolerant Bundle Protocol built for space.

## Key takeaways

- Cerf's self-described biggest blunder: the TCP pseudo-header tied the connection identity to the IP addresses, which broke mobility. A separate connection identifier, as QUIC has, would let an endpoint change address and keep the connection; QUIC survives as long as both ends don't move at once.
- QUIC spread fast because it ran in user space: no operating system vendor had to ship it, and it could be deployed incrementally whenever both sides agreed to use it.
- 32-bit addresses were picked for an experiment; NAT then slowed IPv6 adoption, still roughly 40% worldwide. (IPv5 was a broadcasting experiment that was dropped.)
- For agents, Cerf argues the fix belongs in access and authority, not the network: ephemeral permissions that expire like a credit card, agent identities bound to accountable parties, and an unforgeable (signed) audit trail of external interactions that the agent itself cannot touch.
- Chains of agents misunderstanding each other is his bigger worry than one agent misreading a prompt; he suggests a standard inter-agent language with agreed semantics.
- Good engineering taste: simplicity, one way to do a thing rather than several, good documentation, and implementing and testing before standardising.
- TCP/IP assumes low latency; Earth to Mars is 3.5 to 20 minutes one way, and links come and go with orbits, hence the Bundle Protocol (delay- and disruption-tolerant networking), standardised by the IETF and CCSDS and on the ISS since 2009.

## Links

- [Vint Cerf episode](https://www.developing.dev/p/e080-vint-cerf) — The episode page with timestamps and the full transcript, read from the email. Its other links (podcast apps, timestamps, glossary terms) were tracking redirects only.

## Worth learning next

- How QUIC connection IDs and connection migration work, and what HTTP/3 changes for a Node.js API behind a load balancer.
- Scoped, expiring credentials and signed audit logs for any AI agent you let call your backend APIs.

## Source

- Issue on the web: https://www.developing.dev/p/e080-vint-cerf
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a298ecf43d5b3a8)
