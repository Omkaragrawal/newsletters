---
title: "#253: Why Ransomware Gangs Are Targeting TeamCity"
source: "SecPro"
date: 2026-09-25
topic: security
tags: [ci-cd, deserialization, ransomware, supply-chain-security, vulnerability-management]
link: "https://secpro.substack.com/p/253-why-ransomware-gangs-are-targeting"
gmail_thread: "1a0d96bf0b052e20"
---

## Summary

An analysis of CVE-2026-63077, an unauthenticated remote-code-execution bug in JetBrains TeamCity On-Premises that CISA says ransomware groups are exploiting. The flaw is unsafe XStream deserialisation in the build-agent polling protocol: TeamCity added an allowlist without first clearing XStream's default permissions, enabling a gadget chain (XStream, FreeMarker, Apache DBCP, HSQLDB) that writes a JSP into the web app and runs OS commands. The wider point is that CI/CD servers are high-leverage targets because they hold credentials and trust relationships across the whole delivery chain. The email opens with a sponsor slot.

## Key takeaways

- An allowlist only protects you if it defines the complete permitted set; layering it on top of a library's default permissions left the deserialiser far more open than intended.
- Fixed in TeamCity 2025.11.7 and 2026.1.3 (July 2026); CISA added it to the Known Exploited Vulnerabilities list in August, and over 160 unpatched exposed servers were still tracked in September.
- Indicators: unexpected build agents named `scan*`, `ForbiddenClassException` (blocked payload) and `ConversionException` (attempted or successful exploit) in logs.
- Treat a compromised build server as a credential-compromise event: map and rotate every token, SSH key and cloud credential it could reach, and check artefact integrity.
- Keep CI/CD off the public internet (VPN or extra access control), run the service with minimal OS privileges, separate server from agents, and scope service accounts narrowly.
- Attackers increasingly pick systems with the most useful permissions and relationships, not the most data: VPNs, firewalls, file transfer, identity and CI/CD.

## Links

- [#253: Why Ransomware Gangs Are Targeting TeamCity](https://secpro.substack.com/p/253-why-ransomware-gangs-are-targeting) — The post itself; its links to TeamCity and the CVE record were tracking redirects that could not be resolved.

## Packages and tools

- [TeamCity](https://www.jetbrains.com/teamcity/) — JetBrains CI/CD server affected by CVE-2026-63077. · area: devops-infra
- [XStream](https://x-stream.github.io/) — Java XML serialisation library whose permissive deserialisation enabled the exploit. · area: security

## Worth learning next

- Hardening CI runners and secrets (OIDC short-lived cloud credentials instead of stored keys) for GitHub Actions or similar.
- Unsafe deserialisation in Node.js (for example `node-serialize`, YAML loaders) and safe parsing defaults.

## Source

- Issue on the web: https://secpro.substack.com/p/253-why-ransomware-gangs-are-targeting
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0d96bf0b052e20)
