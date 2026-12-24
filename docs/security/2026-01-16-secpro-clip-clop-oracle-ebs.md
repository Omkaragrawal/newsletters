---
title: "Clip, Clop!"
source: "SecPro"
date: 2026-01-16
topic: security
tags: [ransomware, vulnerabilities, patching, supply-chain-security, threat-landscape]
link: "https://secpro.substack.com/p/clip-clop"
gmail_thread: "19bc7b38443e93f0"
---

## Summary

A profile of the Clop (Cl0p) cybercrime group, active since at least 2019, which favours data theft plus extortion over plain encryption and has shifted to mass exploitation of widely deployed enterprise software. After MOVEit Transfer in 2023, its 2025 campaign exploited CVE-2025-61882, a CVSS 9.8 unauthenticated RCE zero-day in Oracle E-Business Suite: exploitation likely began in July, mass extortion emails (sent from compromised third-party accounts to executives) started in September, and over a hundred organisations may be affected, including one university reporting about 3.5 million stolen records. The piece closes with what defenders should expect and do: faster patching of internet-facing ERP, supply-chain risk reviews, lateral-movement detection and stricter breach-reporting rules. (The web version is now paywalled; the note is written from the full email.)

## Key takeaways

- One zero-day in a widely installed enterprise product (MOVEit, Oracle EBS) yields hundreds of victims at once, so attackers now invest in enterprise-software zero-days instead of single endpoints.
- Clop steals data first and extorts later, often without encrypting anything; backups don't help against "pay or we publish".
- Extortion mail sent from real but compromised third-party accounts passes spam filters and looks credible; treat claims of stolen data as an incident trigger, not spam.
- Inventory every internet-facing third-party app (ERP, file transfer, HR) and patch it on an emergency track; Oracle's first advisories said existing patches were enough, then had to escalate.
- Typical chain: phishing or exploit for initial access, loaders like TrueBot, Cobalt Strike beacons for recon and lateral movement, exfiltration, then double extortion; detection of post-exploitation movement (EDR, threat hunting) matters as much as perimeter patching.

## Links

- [Clop (MITRE ATT&CK S0611)](https://attack.mitre.org/software/S0611/) — Windows ransomware family seen since 2019, derived from CryptoMix and used by TA505; encrypts with AES/RSA/RC4, deletes shadow copies and disables backups and security tools.
- [Cobalt Strike (MITRE ATT&CK S0154)](https://attack.mitre.org/software/S0154/) — Commercial adversary-simulation tool covering the full ATT&CK range; widely abused by groups such as FIN7 and Mustang Panda for C2, credential dumping and lateral movement.
- [Increased Truebot activity (CISA AA23-187A)](https://cisa.gov/news-events/cybersecurity-advisories/aa23-187a) — CISA advisory on Truebot, a botnet used by Clop that spreads via phishing and a Netwrix Auditor flaw and then loads FlawedGrace, Cobalt Strike and the Teleport exfiltration tool. (Chosen as the reference for TrueBot; the issue's own link could not be resolved.)
- [Oracle patches EBS zero-day exploited in Clop data theft attacks](https://www.bleepingcomputer.com/news/security/oracle-patches-ebs-zero-day-exploited-in-clop-data-theft-attacks/) — Oracle's emergency fix for CVE-2025-61882 (EBS 12.2.3 to 12.2.14), which already had a public exploit leaked by another gang. (Matched to the issue's "emergency patch" further-reading item by search.)
- [Oracle E-Business Suite zero-day exploitation (Google Threat Intelligence / Mandiant)](https://cloud.google.com/blog/topics/threat-intelligence/oracle-ebusiness-suite-zero-day-exploitation) — Timeline back to July 2025, RCE through the UiServlet/SyncServlet components, malicious XSL templates stored in the EBS database and in-memory Java implants; recommends patching, querying `XDO_TEMPLATES_B`/`XDO_LOBS` for templates starting `TMP` or `DEF`, blocking outbound traffic from EBS and memory forensics.
- Wall Street Journal summary of the Oracle hack's impact — Listed as further reading in the issue. (not read: link not resolved)

## Worth learning next

- Building an asset inventory and emergency patch process for third-party, internet-facing software in your stack.
- Egress filtering for application servers: why blocking outbound traffic from ERP/app hosts breaks many implant and exfiltration chains.
- MITRE ATT&CK basics for mapping an incident to detection rules.

## Source

- Issue on the web: https://secpro.substack.com/p/clip-clop
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19bc7b38443e93f0)
