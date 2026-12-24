---
title: "Who is MuddyWater?"
source: "SecPro"
date: 2026-03-13
topic: security
tags: [threat-landscape, malware, phishing, mitre-attack, telegram]
link: "https://secpro.substack.com/p/who-is-muddywater"
gmail_thread: "19ce79e5db45fe2b"
---

## Summary

A profile of MuddyWater, an Iranian state-linked espionage group tied to the Ministry of Intelligence and Security and active since at least 2017 under many vendor names (Seedworm, Static Kitten, Mercury, Mango Sandstorm, TEMP.Zagros). It maps the group's usual tradecraft to MITRE ATT&CK: spear-phishing with macro-laden Office files, in-memory PowerShell, legitimate remote admin tools for persistence, obfuscation and masquerading, and backdoors such as POWERSTATS, PowGoop and Mori. It then places the 2025-2026 Operation Olalampo campaign against Middle East and North Africa targets in that history, noting a Telegram-bot command channel and signs of AI-assisted malware. This is a broader companion to SecPro's earlier [Operation Olalampo note](2026-02-27-secpro-muddywater-operation-olalampo.md).

## Key takeaways

- The group's playbook barely changes: phishing (T1566), then scripting interpreters such as PowerShell (T1059), obfuscation (T1027) and masquerading (T1036). Detections built on those techniques keep working even when the malware changes.
- Legitimate remote management tools are a persistence channel; alert on new RMM installs, not only on known malware.
- Command-and-control over common platforms such as Telegram blends with normal traffic, so egress allow-lists and anomaly detection matter more than domain blocklists.
- Infrastructure reuse across campaigns is what lets analysts tie new malware to the same actor.
- The line between espionage, disruption and crime is blurring; long-term access in energy, telecom or government networks is kept for later destructive use.

## Links

- [MuddyWater: Operation Olalampo (Group-IB)](https://group-ib.com/blog/muddywater-operation-olalampo) — The threat-intelligence report the campaign section draws on; found by search, since the issue's source links are tracking redirects. (not read: fetch limit)
- [MuddyWater targets MENA organizations](https://thehackernews.com/2026/02/muddywater-targets-mena-organizations.html) — News coverage of the Olalampo campaign's new malware and Telegram-based C2; found by search. (not read: fetch limit)
- [MuddyWater group profile in MITRE ATT&CK](https://attack.mitre.org/groups/G0069/) — The ATT&CK entry listing the group's aliases and mapped techniques, which the article's tradecraft section follows. (not read: fetch limit)
- Source links on origins, naming, attribution, targeting and loaders — The issue cites vendor and government reports for each claim through tracking links that could not be resolved. (not read: link not resolved)

## Packages and tools

- [MITRE ATT&CK](https://attack.mitre.org/) — Framework of adversary tactics and techniques used to map the group's behaviour. · area: security

## Worth learning next

- Map one of your own incident runbooks to ATT&CK techniques to see which stages you can actually detect.
- Egress control for backend hosts: which outbound destinations a Node.js service really needs.

## Source

- Issue on the web: https://secpro.substack.com/p/who-is-muddywater
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19ce79e5db45fe2b)
