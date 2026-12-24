---
title: "The 2026 Rogue's Gallery"
source: "_secpro (Packt)"
date: 2026-02-06
topic: security
tags: [ransomware, threat-landscape, data-exfiltration, threat-actors]
link: "https://secpro.substack.com/p/the-2026-rogues-gallery"
gmail_thread: "19c3396307493b57"
---

## Summary

A profile of five threat groups that shaped 2025 and are expected to stay active in 2026: Cl0p, Qilin, Akira, CyberVolk and BQT.Lock. For each it covers origin, business model, typical targets and initial-access methods, and recent campaigns. It closes with a forecast of more supply-chain exploitation, AI-assisted intrusion automation and layered extortion, with cybercrime, espionage and ideology increasingly mixed.

## Key takeaways

- Extortion has moved past encryption: Cl0p mass-exploits zero-days in widely deployed enterprise software (MOVEit, then Oracle E-Business Suite in 2025-2026) to steal data at scale and pressure victims by publishing it, often without encrypting files at all.
- Ransomware-as-a-service (Qilin, Akira) means a core team supplies tooling while affiliates break in and split the proceeds, so the same malware turns up with very different intrusion tradecraft.
- Akira's usual entry point is perimeter devices: unpatched VPNs and network appliances plus stolen credentials, followed by public tooling for lateral movement and support for Linux/ESXi so it can encrypt whole hypervisors.
- Hacktivist and state-aligned groups (CyberVolk, BQT.Lock) now use RaaS tooling too, mixing ideological targeting of governments and infrastructure with financial extortion; BQT.Lock takes payment in Monero through Tor leak sites.
- Defensive priorities that follow: patch internet-facing and file-transfer software fast, enforce MFA on remote access, watch for bulk data exfiltration as well as encryption, and keep hypervisor management isolated.

## Packages and tools

- [MOVEit Transfer](https://www.progress.com/moveit) — Managed file transfer product whose zero-day Cl0p exploited in a mass campaign. · area: security
- [Oracle E-Business Suite](https://www.oracle.com/applications/ebusiness/) — ERP suite targeted by Cl0p's 2025-2026 data-theft campaign. · area: security
- [VMware ESXi](https://www.vmware.com/products/cloud-infrastructure/esxi-and-esx) — Hypervisor that Akira's Linux variant encrypts. · area: devops-infra

## Worth learning next

- Exfiltration detection for backend systems: egress monitoring, unusual bulk reads from databases and object stores, and alerting on large downloads from file-transfer services.
- Hardening the remote-access edge (VPN patch cadence, MFA, conditional access) and isolating hypervisor management networks.

## Source

- Issue on the web: https://secpro.substack.com/p/the-2026-rogues-gallery
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19c3396307493b57)
