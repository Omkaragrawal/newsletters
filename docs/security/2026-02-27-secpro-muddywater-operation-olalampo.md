---
title: "MuddyWater: Operation Olalampo"
source: "SecPro"
date: 2026-02-27
topic: security
tags: [malware, phishing, threat-landscape, telegram, rust, security-operations]
link: "https://secpro.substack.com/p/muddywater-operation-olalampo"
gmail_thread: "19c9ffd2203b71ab"
---

## Summary

A technical write-up of Operation Olalampo, a cyber-espionage campaign that Group-IB attributes to MuddyWater (also tracked as Seedworm, TA450, Mango Sandstorm and Earth Vetala), an Iranian state-aligned group active since about 2017. First seen on 26 January 2026 and aimed mainly at government and private organisations in the Middle East and North Africa, it starts with spear-phishing Excel files whose macros drop a modular toolkit: the GhostFetch downloader, the GhostBackDoor implant, the HTTP_VIP downloader (which pulls AnyDesk) and CHAR, a Rust backdoor controlled through a Telegram bot. The piece covers attribution evidence, signs that an LLM helped write the malware, and the defensive controls that would break the chain. (The web version is paywalled; the note is written from the full email.)

## Key takeaways

- The whole chain still begins with a user enabling macros in an Excel attachment disguised as a flight confirmation, corporate report or energy-sector mail; blocking Office macros from the internet removes the entry point.
- Staged, modular malware: a downloader profiles the host (anti-VM, anti-debug, AV checks) and loads the next stage straight into memory, so file-based antivirus sees little; memory analysis and behavioural EDR are what catch it.
- Command and control over a Telegram bot (here named "stager_51_bot") hides in legitimate encrypted traffic; outbound traffic monitoring should flag Telegram API calls from servers and office machines that have no reason to make them.
- Attackers are moving to Rust for implants (cross-platform, fewer existing signatures) and the CHAR backdoor's emoji-laden debug strings point to LLM-assisted development, which lowers the cost of new malware families.
- Attribution rests on overlapping evidence: reused encoding routines, infrastructure dating back to late 2025, consistent TTPs and target choice; researchers watching the Telegram bot could see the operators' post-exploitation commands.
- Post-exploitation includes reverse proxies and SOCKS5 tunnels for lateral movement and browser data stealers, so one phished laptop can become a pivot into the wider network.

## Links

- [Operation Olalampo (Group-IB blog)](https://group-ib.com/blog/muddywater-operation-olalampo) — The original research that the issue is based on: the infection chain, the four malware families, Telegram C2 and the attribution to MuddyWater. (not read: fetch limit)
- [Cyber Threat Intelligence 23 February 2026 (Thailand NCSA)](https://webboard-nsoc.ncsa.or.th/topic/2643/cyber-threat-intelligence-23-february-2026/) — National CERT threat-intelligence bulletin that the web post links for Operation Olalampo; it lists the campaign among that week's notable threats. (not read: fetch limit)
- Further links in the issue (MuddyWater background and Rust malware references) were tracking redirects that could not be resolved. (not read: failed)

## Packages and tools

- [AnyDesk](https://anydesk.com/) — Legitimate remote-desktop tool that the HTTP_VIP downloader installs to give the attackers hands-on control. · area: devops-infra
- [Telegram Bot API](https://core.telegram.org/bots/api) — Bot platform abused here as the command-and-control channel for the CHAR backdoor. · area: messaging-queues

## Worth learning next

- Egress filtering and DNS/HTTP monitoring for servers: which outbound destinations (Telegram, paste sites, remote-desktop relays) your backend hosts should never reach.
- How EDR detects in-memory payload loading, and what logs to keep so an incident can be reconstructed.
- MITRE ATT&CK mapping for phishing-to-backdoor chains, to turn a report like this into detection rules.

## Source

- Issue on the web: https://secpro.substack.com/p/muddywater-operation-olalampo
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19c9ffd2203b71ab)
