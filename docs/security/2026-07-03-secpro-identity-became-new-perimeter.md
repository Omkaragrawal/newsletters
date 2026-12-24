---
title: "Identity Became the New Perimeter"
source: "SecPro"
date: 2026-07-03
topic: security
tags: [identity, zero-trust, mfa, machine-identities, social-engineering]
link: "https://secpro.substack.com/p/identity-became-the-new-perimeter"
gmail_thread: "19f28ba3e9a5d785"
---

## Summary

Part three of _secpro's "How Cybersecurity Changed in 2026" series argues that identity, not the network edge, is now where trust is decided. Cloud, SaaS and remote work dissolved the corporate perimeter, and generative AI made impersonation (tailored phishing, cloned voices, deepfake video) cheap at scale. MFA is now a baseline rather than the finish line, because adversary-in-the-middle kits steal authenticated sessions instead of passwords. The piece describes the shift to continuous, risk-based verification, the fast growth of machine and AI-agent identities, and identity security as a shared responsibility across development, infrastructure, security operations and leadership.

## Key takeaways

- Treat authentication as continuous, not a one-time event: attackers now hijack session tokens after a successful MFA login, so a clean login at the start of a session proves little about the rest of it.
- Adversary-in-the-middle phishing kits proxy real login pages, letting victims complete MFA while the attacker captures the session; recovery flows, trusted devices, MFA fatigue and browser-session malware are other common bypasses.
- Risk-based access weighs device health, location, access patterns, app usage, typing behaviour and history, so a routine login on a managed laptop stays low-friction while a privileged action from an unknown device triggers step-up checks.
- Machine identities (service accounts, API keys, workload credentials, certificates) often outnumber people, hold broad privileges, run constantly and get less scrutiny, which makes them attractive for persistent access.
- Deciding what an AI agent may access is an identity problem: govern agents with the same lifecycle, least privilege and monitoring as human and workload identities.
- Generative AI removes the old phishing tells (bad grammar, awkward phrasing) and adds context mined from public profiles, so payment and approval requests need out-of-band verification.

## Links

- [NIST SP 800-207: Zero Trust Architecture](https://csrc.nist.gov/pubs/sp/800/207/final) — NIST's definition of zero trust, where no user, device or app gets implicit trust from network location or a past login. (not read: fetch limit)
- [CISA and NSA identity and access management guidance](https://www.cisa.gov/news-events/alerts/2023/03/21/cisa-and-nsa-release-enduring-security-framework-guidance-identity-and-access-management) — Enduring Security Framework recommendations for administrators on defending identity systems. (not read: fetch limit)
- [Mandiant M-Trends 2026](https://cloud.google.com/security/resources/m-trends) — Google Cloud's annual frontline report on how intrusions start and spread. (not read: fetch limit)
- [Verizon 2026 Data Breach Investigations Report](https://www.verizon.com/business/resources/reports/dbir/) — Breach statistics cited for incidents that begin with trusted, stolen credentials rather than exploited infrastructure. (not read: fetch limit)

## Worth learning next

- Session-token hardening for Node.js APIs: short-lived tokens, token binding, refresh rotation and detecting session reuse from new devices.
- Managing workload identities on AWS (IAM roles, OIDC federation for CI, secret rotation) instead of long-lived API keys.

## Source

- Issue on the web: https://secpro.substack.com/p/identity-became-the-new-perimeter
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19f28ba3e9a5d785)
