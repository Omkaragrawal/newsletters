---
title: "#240: Learning More Lilith"
source: "Packt SecPro"
date: 2026-04-17
topic: security
tags: [threat-intelligence, supply-chain-security, npm, infostealers, post-quantum, identity-security]
link: "https://secpro.substack.com/p/240-learning-more-lilith"
gmail_thread: "19d9c3247d2f1189"
---

## Summary

SecPro issue 240. The featured piece is a readers'-choice guide to Lilith, an advanced offensive security tool the editors warn is not for beginners (they point newcomers to Metasploit instead); the guide itself sits behind the paywall on the web. The free part is a threat-news roundup (state actors hijacking DNS via routers, an Intune mass-wipe, ClickFix paste-and-run attacks, macOS and mobile infostealers, the Axios npm supply-chain compromise, trojanised copies of the leaked Claude Code source) and a reading list on quantum risk to cryptography and AI's effect on the attacker-defender balance.

## Key takeaways

- Identity is the blast radius: one compromised admin credential was enough to wipe about 80,000 devices through Microsoft Intune with no malware at all, so admin actions in device-management and cloud consoles need MFA, approval workflows and limits on bulk operations.
- npm supply-chain risk now comes through maintainer social engineering: North Korean actors used fake Teams/Slack meetings to take over an Axios maintainer account and publish malicious versions; pin versions, use lockfiles and watch for unexpected publishes of core dependencies.
- "ClickFix" (convincing users to paste and run clipboard commands) has become a leading initial-access method because it sidesteps attachment and download scanning.
- Leaked or popular developer tooling is bait: trojanised GitHub copies of the leaked Claude Code source carried infostealers, so only install dev tools from official sources.
- Several papers argue quantum computers may break today's public-key cryptography before 2030, which keeps pushing crypto-agility and post-quantum migration planning onto roadmaps.

## Links

The email links are tracking redirects and the pages could not be opened, so items are listed by title.

### Investigative matters

- Beginner's guide to Lilith (SecPro) — Walkthrough of the Lilith tool for readers who asked for it; paywalled on the web. (not read: paywall)

### News bytes

- APT28 exploiting routers for DNS hijacking — Russian state group abusing vulnerable routers for adversary-in-the-middle theft of credentials and tokens. (not read: fetch limit)
- Iran-linked Handala wipes 80,000 devices via Intune — Mass remote wipe issued with one compromised admin credential. (not read: fetch limit)
- Paste-and-run attacks dominate initial access — ClickFix-style lures that trick users into running clipboard commands. (not read: fetch limit)
- Mac infostealers surge with new obfuscation — Atomic Stealer and MacSync using AppleScript obfuscation and fake Homebrew prompts to steal Keychain data and wallets. (not read: fetch limit)
- Vidar infostealer returns — Improved anti-analysis and browser injection after rival stealers were disrupted. (not read: fetch limit)
- SparkCat malware expands to Western targets — Mobile stealer that uses OCR to read crypto seed phrases from screenshots. (not read: fetch limit)
- Axios supply-chain attack via social engineering — Maintainer account compromise leading to malicious npm releases of the HTTP client. (not read: fetch limit)
- Claude Code leak weaponised with malware — Trojanised repositories of the leaked source embedding infostealers. (not read: fetch limit)
- Rise of espionage ecosystems — APT groups combining AI, fileless malware and behavioural mimicry for long-term persistence. (not read: fetch limit)
- Iran-linked cyber operations persist despite ceasefire — Continued targeting of infrastructure and ICS environments. (not read: fetch limit)

### From the academy

- Quantum computers could crack cybersecurity systems before 2030 (Jacob Smith) — Research suggesting current public-key systems may fall this decade. (not read: fetch limit)
- AI helped spark a quantum breakthrough impacting encryption — Papers where AI assistance sped up quantum progress relevant to breaking encryption. (not read: fetch limit)
- Agentic AI and cybersecurity risk landscape — How frontier AI may favour attackers in the near term. (not read: fetch limit)
- Integrating an AI-blockchain framework with spider monkey optimization for IoMT security (Alatawi et al.) — Hybrid architecture for securing medical IoT data. (not read: fetch limit)
- Cybersecurity governance under the Jordanian National Cyber Security Framework (MDPI) — Policy and governance gaps in a national framework. (not read: fetch limit)
- Future directions in cyber security: trends, threats and countermeasures — Preprint on layered defences for cloud and AI-era threats. (not read: fetch limit)
- AI-driven cybersecurity: offensive vs defensive advantage — Briefing arguing AI lowers barriers for attackers more than defenders. (not read: fetch limit)
- Cybersecurity implications of accelerated AI adoption in cloud systems — Misconfiguration and identity risks from fast AI cloud deployments. (not read: fetch limit)
- Post-quantum security urgency: cryptographic transition challenges — Review of scalability and interoperability barriers to quantum-resistant crypto. (not read: fetch limit)

## Packages and tools

- [Infisical](https://github.com/Infisical/infisical) — Open-source secrets manager showing who can access each secret and when it was rotated (issue sponsor). · area: security
- [Metasploit](https://github.com/rapid7/metasploit-framework) — Penetration testing framework, suggested as the beginner-friendly alternative. · area: security
- [axios](https://www.npmjs.com/package/axios) — Popular HTTP client whose maintainer account was compromised to publish malicious versions. · area: http-networking

## Worth learning next

- npm supply-chain hardening for Node.js services: lockfiles, provenance, publish alerts and minimal install scripts.
- Least privilege and break-glass controls for admin identities in cloud and device-management consoles.

## Source

- Issue on the web: https://secpro.substack.com/p/240-learning-more-lilith
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19d9c3247d2f1189)
