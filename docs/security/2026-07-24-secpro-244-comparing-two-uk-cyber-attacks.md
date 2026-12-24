---
title: "#244: Comparing Two Modern UK Cyber Attacks"
source: "SecPro"
date: 2026-07-24
topic: security
tags: [social-engineering, identity-security, mfa, zero-trust, incident-response, business-continuity]
link: "https://secpro.substack.com/p/244-comparing-two-modern-uk-cyber"
gmail_thread: "19f94e16020c1f09"
---

## Summary

Compares the 2024 Transport for London breach and the 2025 Marks & Spencer attack to show a shared pattern: attackers got in by social engineering and compromised identities (including via help desks), not by advanced malware or zero-days, then used legitimate admin tools. The outcomes differed with the business model: TfL's centred on public-service continuity and ended in prosecutions, while M&S lost online ordering, fulfilment and sales for a long stretch at large financial cost. The lesson drawn is that identity, privileged access, support workflows and resilience are now the main security boundary.

## Key takeaways

- Highly disruptive attacks no longer need novel exploits: stolen or socially engineered credentials plus legitimate admin tooling are enough, and activity through a valid account is hard to tell from normal work.
- Help desks and identity admins are prime targets because they can legitimately reset access; give them strong caller verification that resists social engineering.
- Treat phishing-resistant MFA, privileged access management and monitoring of unusual authentication as baseline controls, not extras.
- Plan for intrusion, not just prevention: detect fast, limit lateral movement, restore critical services and communicate, since attacks are now public, board-level business events.
- Update threat models: young, loosely organised groups (the Scattered Spider ecosystem) reached major impact, so capability is no longer a proxy for sophistication.

## Links

- [TfL update on its cyber security incident](https://tfl.gov.uk/info-for/media/press-releases/tfl-provides-update-on-ongoing-cyber-security-incident) — TfL's September 2024 statement on the intrusion and its response. (not read: fetch limit)
- [M&S cyber incident update](https://corporate.marksandspencer.com/media/press-releases/cyber-incident-further-update-0) — M&S statement on the 2025 incident and its impact on online services. (not read: fetch limit)

### Further reading

- [Phishing attacks: defending your organisation (NCSC)](https://www.ncsc.gov.uk/guidance/phishing) — UK NCSC's layered guidance for defending against phishing. (not read: fetch limit)
- [Zero Trust Architecture, SP 800-207 (NIST)](https://csrc.nist.gov/pubs/sp/800/207/final) — NIST's reference definition of zero trust architecture. (not read: fetch limit)
- [Zero Trust Maturity Model (CISA)](https://www.cisa.gov/zero-trust-maturity-model) — CISA's staged model for moving to zero trust across identity, devices, networks, apps and data. (not read: fetch limit)
- [MITRE ATT&CK: Valid Accounts (T1078)](https://attack.mitre.org/techniques/T1078/) — Technique entry for attackers using legitimate credentials for access and persistence. (not read: fetch limit)
- [MITRE ATT&CK: Phishing (T1566)](https://attack.mitre.org/techniques/T1566/) — Technique entry for phishing as initial access. (not read: fetch limit)
- [Scattered Spider advisory (CISA/FBI)](https://www.cisa.gov/news-events/cybersecurity-advisories/aa23-320a) — Joint advisory on the group's social engineering and identity-based tactics. (not read: fetch limit)
- [Implementing phishing-resistant MFA (CISA)](https://cisa.gov/sites/default/files/publications/fact-sheet-implementing-phishing-resistant-mfa-508c.pdf) — CISA fact sheet on FIDO and PKI-based MFA that resists phishing. (not read: fetch limit)

## Worth learning next

- Passkeys / WebAuthn (FIDO2) for your own admin and internal tools, and how to roll them out to support staff first.
- Help-desk identity verification flows and privileged access management with just-in-time elevation on AWS (IAM Identity Center).

## Source

- Issue on the web: https://secpro.substack.com/p/244-comparing-two-modern-uk-cyber
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19f94e16020c1f09)
