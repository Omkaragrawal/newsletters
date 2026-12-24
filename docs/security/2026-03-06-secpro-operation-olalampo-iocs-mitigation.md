---
title: "Operation Olalampo: Indicators of Compromise, Mitigation Strategies, and Implications for the 2026 Threat Landscape"
source: "_secpro (Packt)"
date: 2026-03-06
topic: security
tags: [threat-intelligence, malware, phishing, detection-engineering, apt]
link: "https://secpro.substack.com/p/operation-olalampo-indicators-of"
gmail_thread: "19cc41b6bf8d577a"
---

## Summary

A write-up of Operation Olalampo, a cyber-espionage campaign that Group-IB attributed to the Iran-linked group MuddyWater, first seen in January 2026 against organisations in the Middle East and North Africa. It used phishing documents with macros to drop a modular malware set (GhostFetch and HTTP_VIP downloaders, GhostBackDoor, and a Rust backdoor called CHAR that takes commands over Telegram bots). The post lists the indicators of compromise by category, then the layered defences that would catch or block each stage, and ends with what the campaign says about 2026 threats, including signs that AI helped write the malware.

## Key takeaways

- Command and control over legitimate services (Telegram bots here) is hard to block wholesale, so watch for unusual outbound calls to such APIs from hosts that should not make them.
- Short-lived C2 domains registered just before an attack defeat static blocklists; pair IoC feeds with behavioural detection (in-memory payloads, reflective loading, SOCKS5 proxy traffic).
- Classic persistence is still the tell: a new service with an official-sounding name (MicrosoftVersionUpdater), startup registry changes, and legitimate remote tools like AnyDesk installed unexpectedly.
- Macros disabled by default, attachment sandboxing and user training still address the main entry point: phishing documents that ask users to "enable content".
- Modular malware (separate downloader, backdoor and exfiltration pieces) lets attackers swap one component without rebuilding the chain, so detection should cover each stage.
- Document metadata (author names reused across campaigns) helps attribution.

## Links

- No content links in the issue; it cites Group-IB's research without a link.

## Packages and tools

- [Werkzeug](https://github.com/pallets/werkzeug) — Python WSGI toolkit the attackers used for their lightweight C2 backend · area: web-frameworks
- [AnyDesk](https://anydesk.com/) — Legitimate remote-desktop tool abused for persistent access · area: devops-infra

## Worth learning next

- Egress monitoring and DNS logging for backend fleets: how to spot new outbound destinations from servers.
- Basics of EDR signals (service creation, registry run keys, in-memory execution) and how they map to MITRE ATT&CK.

## Source

- Issue on the web: https://secpro.substack.com/p/operation-olalampo-indicators-of
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19cc41b6bf8d577a)
