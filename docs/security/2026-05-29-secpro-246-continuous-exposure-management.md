---
title: "#246: Exposure Therapy for the Threat Landscape"
source: "_secpro"
date: 2026-05-29
topic: security
tags: [exposure-management, attack-surface, vulnerability-management, iam, cloud-security, threat-intelligence]
link: "https://secpro.substack.com/p/246-exposure-therapy-for-the-threat"
gmail_thread: "19e747f09bdcd535"
---

## Summary

This _secpro issue explains continuous exposure management: replacing yearly audits and pen tests with an ongoing loop of finding, ranking, validating and fixing weaknesses. It opens with 2026 incidents (RansomHub's double extortion, Scattered Spider talking helpdesks into resetting MFA, Volt Typhoon's long-term persistence in critical infrastructure, AI-generated phishing and voice scams, and holiday-season supply-chain breaches) to show that most organisations don't know where they are exposed. It then walks through the practice areas (attack surface management, vulnerability management, security validation, IAM, cloud posture management, threat intelligence, SOC monitoring), names three open-source tools for each, and closes with the cultural side and the metrics to track.

## Key takeaways

- An exposure is any weakness or access path, not just a CVE: weak passwords, excess permissions, public buckets, insecure APIs, forgotten dev servers, exposed admin panels, legacy systems and supplier access.
- Prioritise rather than patch everything: rank by exploit availability, internet exposure, asset criticality, privilege level, business impact and active attacker interest, using threat intel to move actively exploited bugs to the front.
- Validate controls instead of assuming they work: breach and attack simulation, automated pen testing and adversary emulation (MITRE Caldera, Atomic Red Team, Infection Monkey) show whether detection actually fires.
- Human processes are part of the attack surface: Scattered Spider got in by impersonating staff to helpdesks, so MFA reset and account recovery procedures need the same scrutiny as code.
- Track remediation time, internet-facing asset counts, patch performance, identity risk, control effectiveness and mean time to detect to show the programme is improving.

## Links

- The issue's background links on ransomware and cloud exploitation, RansomHub, Scattered Spider and Volt Typhoon, and its tool links, are Substack redirects; the tools are listed below with their project pages. (not read: failed)

## Packages and tools

- [OWASP Amass](https://github.com/owasp-amass/amass) — External asset discovery, DNS enumeration and subdomain mapping. · area: security
- [Nmap](https://nmap.org/) — Network discovery and port scanner for finding exposed hosts and services. · area: security
- [theHarvester](https://github.com/laramies/theHarvester) — OSINT tool that gathers domains, emails and public infrastructure about a target. · area: security
- [OpenVAS / Greenbone](https://github.com/greenbone/openvas-scanner) — Full vulnerability scanner for known CVEs and misconfigurations. · area: security
- [Nikto](https://github.com/sullo/nikto) — Web server scanner for dangerous files, outdated software and insecure configuration. · area: security
- [Trivy](https://github.com/aquasecurity/trivy) — Vulnerability scanner for container images, IaC, cloud and dependencies, common in DevSecOps pipelines. · area: security
- [MITRE Caldera](https://github.com/mitre/caldera) — Automated adversary emulation built on MITRE ATT&CK techniques. · area: security
- [Atomic Red Team](https://github.com/redcanaryco/atomic-red-team) — Library of small attack simulations to test detections. · area: security
- [Infection Monkey](https://github.com/guardicore/monkey) — Breach and attack simulation for lateral movement, credential exposure and segmentation gaps. · area: security
- [Keycloak](https://github.com/keycloak/keycloak) — Open-source identity and access management with SSO, MFA and federation. · area: security
- [FreeIPA](https://www.freeipa.org/) — Linux identity management with central authentication and policy. · area: security
- [Authelia](https://github.com/authelia/authelia) — Authentication and authorisation server adding MFA and access policies in front of web apps. · area: security
- [Prowler](https://github.com/prowler-cloud/prowler) — Cloud security assessment tool, strongest on AWS best-practice checks. · area: security
- [ScoutSuite](https://github.com/nccgroup/ScoutSuite) — Multi-cloud security posture auditing for AWS, Azure, GCP and Oracle Cloud. · area: security
- [CloudSploit](https://github.com/aquasecurity/cloudsploit) — Detects insecure cloud configurations and compliance issues. · area: security
- [MISP](https://github.com/MISP/MISP) — Threat intelligence sharing platform for indicators of compromise. · area: security
- [OpenCTI](https://github.com/OpenCTI-Platform/opencti) — Cyber threat intelligence platform for correlating threat data. · area: security
- [YARA](https://github.com/VirusTotal/yara) — Pattern-matching rules for identifying malware families and suspicious files. · area: security
- [Wazuh](https://github.com/wazuh/wazuh) — Open-source SIEM, endpoint monitoring and intrusion detection. · area: observability
- [Suricata](https://github.com/OISF/suricata) — High-performance network IDS/IPS with deep packet inspection. · area: security
- [Zeek](https://github.com/zeek/zeek) — Network analysis framework producing detailed traffic logs for detection. · area: observability

## Worth learning next

- Running Prowler or ScoutSuite against your AWS accounts and Trivy in CI to see your own exposure list.
- Risk-based vulnerability prioritisation (EPSS, CISA KEV) for a backend team's dependency alerts.
- Hardening account recovery and MFA reset flows against helpdesk social engineering.

## Source

- Issue on the web: https://secpro.substack.com/p/246-exposure-therapy-for-the-threat
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19e747f09bdcd535)
