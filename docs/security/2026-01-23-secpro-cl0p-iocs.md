---
title: "Cl0p's IoCs"
source: "SecPro"
date: 2026-01-23
topic: security
tags: [ransomware, incident-response, threat-landscape, data-exfiltration, detection]
link: "https://secpro.substack.com/p/cl0ps-iocs"
gmail_thread: "19bebb217fc69745"
---

## Summary

A practitioner piece on the indicators of compromise (IoCs) left by Cl0p (Clop), the extortion-focused ransomware group tied to the TA505 ecosystem and active since at least 2019. It walks through the signs in order: exploitation of perimeter file-transfer products, Windows post-exploitation and persistence, network-level exfiltration, the file and ransom-note markers when encryption does happen, and the infrastructure (Tor, short-lived domains) behind it. The central point is that Cl0p is best detected as a pattern of behaviour over days or weeks, not by a single hash or signature, because the group often steals data quietly and may never encrypt anything.

## Key takeaways

- Watch your internet-facing file-transfer services first: Cl0p has repeatedly entered through zero-days in Accellion FTA, GoAnywhere MFT and MOVEit Transfer, so unusual HTTP requests to them, new processes under their service account and web shells or scripts in the app directory are the earliest signs.
- Detection should be behavioural: binary hashes have little lasting value because affiliates recompile and customise often; the sequence and timing of LOLbin use (PowerShell, rundll32, mshta, wmic), Defender tampering and privileged-account creation near a vulnerable service is the stronger signal.
- Persistence is ordinary: Run keys, innocuously named scheduled tasks, and backup admin accounts named to match existing conventions, often added to Domain Admins outside change windows.
- Exfiltration is the tell when there is no encryption: multi-gigabyte 7-Zip or WinRAR archives in temp folders or shares, followed by sustained HTTPS uploads to cloud storage or VPS hosts, stand out by volume and duration rather than protocol.
- Long, quiet dwell time is itself an indicator: off-hours access to sensitive shares, logins from unusual hosts and admin actions through service accounts; correlating these weak signals across logs is what allows early containment.
- Infrastructure clues include Tor connections from hosts that never use Tor and DNS lookups of newly registered, privacy-protected domains used once per campaign, so time-based correlation matters.

## Links

- Cl0p threat-actor profile — The post links a reference page on the group in every mention of its name; the email only carries a tracking redirect. (not read: link not resolved)

## Packages and tools

- [7-Zip](https://www.7-zip.org/) — File archiver; large archives created just before unusual outbound traffic are a recurring forensic marker in Cl0p cases. · area: utilities
- [WinRAR](https://www.win-rar.com/) — Archiver also used by attackers to stage data before exfiltration. · area: utilities
- [MOVEit Transfer](https://www.progress.com/moveit) — Managed file transfer product exploited by Cl0p at scale. · area: security
- [GoAnywhere MFT](https://www.fortra.com/products/secure-file-transfer/goanywhere-mft) — Managed file transfer product exploited by Cl0p. · area: security

## Worth learning next

- What logging you need on an internet-facing service (request logs, process creation, file writes in app paths) to spot exploitation before data leaves.
- Egress monitoring on AWS: VPC Flow Logs and GuardDuty findings for unusual outbound volume from app or file-transfer hosts.
- MITRE ATT&CK techniques for exfiltration and persistence, mapped to what your own stack would log.

## Source

- Issue on the web: https://secpro.substack.com/p/cl0ps-iocs
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19bebb217fc69745)
