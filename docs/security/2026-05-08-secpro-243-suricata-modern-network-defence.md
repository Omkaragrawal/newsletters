---
title: "#243: Suricata in Modern Network Defence"
source: "SecPro"
date: 2026-05-08
topic: security
tags: [network-security, intrusion-detection, ransomware, threat-detection, data-exfiltration]
link: "https://secpro.substack.com/p/243-suricata-in-modern-network-defence"
gmail_thread: "19e087062c87c958"
---

## Summary

_secpro argues that network telemetry still matters in an endpoint- and identity-centred era because attackers must move data across networks, and uses the 2025 ransomware and extortion attack on the Kido nursery chain (children's records stolen and leaked by the Radiant group) as a lens. It explains how Suricata works (multi-threaded L3 to L7 inspection, protocol decoding for HTTP, TLS, DNS, SMB, Kerberos and more, signatures plus anomaly detection, EVE JSON metadata) and walks the kill chain stage by stage: initial access and C2, lateral movement, staging and exfiltration, showing what Suricata would surface at each. It closes on operating it well (tuning, baselines, SIEM integration, retention) and lists alternatives: Arkime, Security Onion, Snort, Wazuh and Zeek.

## Key takeaways

- Exfiltration is often the noisiest phase: large outbound transfers, archive uploads, rare destinations, odd hours and DNS tunnelling leave metadata even when payloads are encrypted.
- With TLS everywhere, value shifts to metadata: JA3/JA4 fingerprints, certificate details and beacon intervals identify suspicious sessions without decryption, and affiliates reusing tooling makes those patterns repeat across victims.
- East-west visibility catches lateral movement (SMB share enumeration, PsExec-style service creation, remote PowerShell, odd Kerberos tickets); flat networks with broad privileges magnify impact.
- Keep EVE JSON logs long enough to hunt retrospectively: when a new indicator (domain, JA3) appears, search weeks of history to date the intrusion.
- Network sensors (VPC traffic mirroring, Kubernetes ingress, transit gateways) give telemetry attackers can't tamper with the way they can disable endpoint agents.
- An untuned IDS drowns analysts; the difference is rule tuning, environment baselines, enrichment and correlating alerts into behaviour chains rather than judging single alerts.

## Links

- [Suricata](https://suricata.io/) — Open source IDS, IPS and network security monitoring engine from the OISF. (not read: fetch limit)
- [Kido nursery breach reporting (The Register)](https://www.theregister.com/2025/09/25/ransomware_gang_publishes_toddlers_images/) — Coverage of the Radiant gang stealing and publishing data on children from Kido nurseries to pressure for ransom. (not read: fetch limit)
- [Arkime](https://arkime.com/) — Open source full packet capture and session search. (not read: fetch limit)
- [Security Onion](https://securityonionsolutions.com/) — Free Linux distribution bundling network and host monitoring, including Suricata and Zeek. (not read: fetch limit)
- [Snort](https://www.snort.org/) — Long-standing open source IDS/IPS with its own rule language. (not read: fetch limit)
- [Wazuh](https://wazuh.com/) — Open source SIEM and XDR platform. (not read: fetch limit)
- [Zeek](https://zeek.org/) — Network analysis framework producing rich protocol logs for hunting. (not read: fetch limit)

## Packages and tools

- [Suricata](https://github.com/OISF/suricata) — Multi-threaded IDS/IPS/NSM engine with protocol decoding, file extraction and EVE JSON output. · area: security
- [Arkime](https://github.com/arkime/arkime) — Packet capture indexing and search. · area: security
- [Security Onion](https://github.com/Security-Onion-Solutions/securityonion) — Network security monitoring distribution. · area: security
- [Snort](https://github.com/snort3/snort3) — Open source intrusion prevention system. · area: security
- [Wazuh](https://github.com/wazuh/wazuh) — Open source SIEM and endpoint security platform. · area: security
- [Zeek](https://github.com/zeek/zeek) — Network monitoring and protocol logging framework. · area: security
- [Emerging Threats rules](https://rules.emergingthreats.net/) — Community and commercial Suricata/Snort rulesets for C2, malware and exploit traffic. · area: security

## Worth learning next

- VPC traffic mirroring on AWS feeding a Suricata sensor, and shipping EVE JSON into your log pipeline.
- Egress monitoring for your own services: baselines for outbound volume and destinations, alerts on rare domains.

## Source

- Issue on the web: https://secpro.substack.com/p/243-suricata-in-modern-network-defence
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19e087062c87c958)
