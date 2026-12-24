---
title: "#244: Hopping over the FortiGate"
source: "SecPro"
date: 2026-05-15
topic: security
tags: [incident-response, ai-attacks, threat-intelligence, open-source-tools, firewalls]
link: "https://secpro.substack.com/p/244-hopping-over-the-fortigate"
gmail_thread: "19e2c650af2a7f44"
---

## Summary

The fourth entry in SecPro's open-source tools series uses the 2026 FortiGate campaign as a case study. Attackers with modest skills used commercial AI tools to read scan results, write scripts, guess credentials and manage hundreds of exposed Fortinet firewalls at once, then pivoted from the firewalls into internal networks. The article argues that victims mostly failed at coordination, not detection: alerts sat in separate tools, indicators weren't correlated, and related intrusions were handled as isolated incidents. It then shows how TheHive, an open-source incident response and case management platform, with Cortex enrichment, MITRE ATT&CK mapping and MISP sharing, addresses those gaps, and lists what a mature deployment needs.

## Key takeaways

- The campaign needed no zero-day: Amazon's threat intel counted 600+ FortiGate devices in 55+ countries compromised in about five weeks through internet-exposed management ports and weak single-factor passwords, with AI tools doing the planning and scripting. Closing management interfaces and enforcing MFA would have stopped it.
- AI turns moderately skilled attackers into campaign-scale operators, so defenders need automated enrichment and correlation; humans can't triage thousands of repetitive alerts by hand.
- Think in campaigns, not alerts: linking cases through shared observables (the same C2 server or scanning range) reveals a coordinated attack that looks like noise per device.
- A compromised firewall is a silent persistence point holding VPN configs, tokens, admin credentials and topology, so after a perimeter-device incident rotate those secrets too.
- An IR platform only helps if it is wired in: feed it from SIEM, EDR, firewall and identity logs automatically, standardise response with task templates and playbooks, and keep good, centralised, long-retained logs.

## Links

### In the article

- [AI-augmented threat actor accesses FortiGate devices at scale (AWS Security Blog)](https://aws.amazon.com/blogs/security/ai-augmented-threat-actor-accesses-fortigate-devices-at-scale) — Amazon Threat Intelligence's write-up: a Russian-speaking, financially motivated actor hit 600+ FortiGates in 55+ countries between January 11 and February 18, 2026 using exposed management ports and weak credentials, not vulnerabilities, with several generative AI services for planning and tooling; it recommends removing management exposure, MFA, VPN credential rotation, patching, segmentation, backup hardening and post-exploitation monitoring.
- TheHive (StrangeBee) product pages, the project overview and the case management features page, are linked only through Substack redirects. (not read: failed)

### Further reading

- CSO Online's breakdown of the Russian group using AI against weakly protected Fortinet firewalls is linked only through a Substack redirect; the issue describes it as covering how AI workflows combined with exposed infrastructure and poor credential practice. (not read: failed)

## Packages and tools

- [TheHive](https://github.com/TheHive-Project/TheHive) — Open-source security incident response and case management platform for SOCs and CSIRTs, with case correlation and task templates. · area: security
- [Cortex](https://github.com/TheHive-Project/Cortex) — Analysis and automation engine that enriches observables (IPs, domains, hashes) against threat intel, passive DNS, WHOIS and VirusTotal. · area: security
- [MISP](https://github.com/MISP/MISP) — Open-source threat intelligence sharing platform that integrates with TheHive. · area: security
- [MITRE ATT&CK](https://attack.mitre.org/) — Framework of adversary tactics and techniques for classifying incidents. · area: security
- [VirusTotal](https://www.virustotal.com/) — Malware and URL reputation service used for enrichment. · area: security

## Worth learning next

- Hardening admin surfaces on your own infrastructure (no public management ports, MFA, bastion or VPN-only access) on AWS.
- Basic incident response workflow: observables, enrichment, case linking and playbooks, even for a small team.
- Centralised, long-retained security logging as a prerequisite for any investigation.

## Source

- Issue on the web: https://secpro.substack.com/p/244-hopping-over-the-fortigate
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19e2c650af2a7f44)
