---
title: "#257: From SSO bypass to stolen credentials"
source: "SecPro"
date: 2026-10-23
topic: security
tags: [authentication, incident-response, vulnerability-management, secrets-management]
link: "https://secpro.substack.com/p/257-from-sso-bypass-to-stolen-credentials"
gmail_thread: "1a1699b69bad3669"
---

## Summary

The issue traces how two FortiCloud single sign-on vulnerabilities gave attackers firewall configurations and lasting access, and how that may connect to the later FortiBleed credential campaign. CVE-2025-59718 was a SAML signature-verification flaw that let crafted assertions become admin sessions, followed within days by configuration downloads. CVE-2026-24858 let an attacker with their own FortiCloud account and registered device log into devices owned by other accounts, and hit devices that were fully updated at the time. Observed intrusions exported configs, created extra local admins and changed VPN access within seconds. The author separates what the evidence shows from the vendor's assessment that stolen material was reused later.

## Key takeaways

- SAML assertion verification is a privileged security boundary: if signatures are not verified, an assertion becomes admin authority with no real login.
- Authentication is not authorisation: the second flaw authenticated a real identity but let it administer another customer's device.
- Inventory every route to privileged access (local admin, cloud SSO, other identity providers, automation) and check that each enforces MFA and intended controls.
- Patching closes the entry point but does not retrieve a stolen configuration or remove admin accounts and VPN changes an attacker added.
- A copied password verifier enables offline guessing that lockout controls cannot stop, and a config is also a map of the network.
- Investigate by joining SSO login, config download, admin creation and VPN changes per device and session; preserve evidence before recovery and replace secrets from a trusted environment.

## Links

- [Fortinet: Analysis of reported credential compromise of FortiGate devices](https://www.fortinet.com/blog/psirt-blogs/analysis-of-reported-credential-compromise-of-fortigate-devices) — Fortinet's FortiBleed assessment: not a new vulnerability, but credentials reused from the incidents behind FG-IR-26-060 and FG-IR-25-647 plus brute force against weak, MFA-less logins. It lists recovery steps such as ending sessions, resetting credentials, enabling MFA and restricting management access.
- [Fortinet PSIRT FG-IR-25-647](https://www.fortiguard.com/psirt/FG-IR-25-647) — Advisory for CVE-2025-59718 and CVE-2025-59719 (CVSS 9.8) in FortiOS, FortiWeb, FortiProxy and FortiSwitchManager: improper SAML signature verification lets an unauthenticated attacker bypass FortiCloud SSO login when that feature is enabled.
- [CVE-2025-59718 record](https://www.cve.org/CVERecord?id=CVE-2025-59718) — The CVE entry for the FortiCloud SSO SAML signature-verification flaw. (not read: failed)
- [Arctic Wolf: Malicious SSO logins on FortiGate devices after CVE-2025-59718 and CVE-2025-59719](https://arcticwolf.com/resources/blog-uk/arctic-wolf-observes-malicious-sso-logins-on-fortigate-devices-following-disclosure-of-cve-2025-59718-and-cve-2025-59719/) — Arctic Wolf reports intrusions from 12 December 2025 where attackers used malicious SSO logins, usually against the admin account, then downloaded device configurations. It lists source addresses and recommends credential resets, restricted management access, upgrades or disabling FortiCloud SSO.
- [Fortinet: Analysis of single sign-on abuse on FortiOS](https://www.fortinet.com/blog/psirt-blogs/analysis-of-sso-abuse-on-fortios) — Fortinet's January 2026 analysis of SSO abuse against fully updated devices, which recorded local administrator creation after malicious SSO logins and described temporarily disabling FortiCloud SSO. (summary from the article)
- [Fortinet PSIRT FG-IR-26-060](https://www.fortiguard.com/psirt/FG-IR-26-060) — Advisory for CVE-2026-24858, an actively exploited authentication bypass letting someone with their own FortiCloud account and registered device log into other customers' devices that have FortiCloud SSO enabled. On FortiOS 7.4 it is fixed from 7.4.11.
- [CVE-2026-24858 record](https://www.cve.org/CVERecord?id=CVE-2026-24858) — The CVE entry for the cross-account FortiCloud SSO authentication bypass. (summary from the article)
- [Arctic Wolf: Malicious configuration changes on FortiGate devices via SSO accounts](https://arcticwolf.com/resources/blog/arctic-wolf-observes-malicious-configuration-changes-fortinet-fortigate-devices-via-sso-accounts/) — From 15 January 2026, an automated campaign created generic persistent accounts, gave them VPN access and exported firewall configs within seconds; it resembles the December activity and comes with patching and credential-reset advice.
- [Arctic Wolf: Inside FortiBleed, reverse engineering CyberStrike Harvester](https://arcticwolf.com/resources/blog/inside-fortibleed-reverse-engineering-the-cyberstrike-harvester-behind-a-global-fortigate-credential-factory/) — Reverse engineering of a recovered CyberStrike Harvester binary, showing how captured FortiGate traffic and configs are turned into cracked credentials used to reach Active Directory and SMB shares. It recommends rotation and session termination and leaves the campaign unattributed.

## Packages and tools

- [Hashcat](https://hashcat.net/hashcat/) — Password cracker named among the FortiBleed tooling Arctic Wolf examined. · area: security
- [Hashtopolis](https://github.com/hashtopolis/server) — Distributed hashcat job manager, also part of the recovered FortiBleed infrastructure. · area: security

## Worth learning next

- Correct SAML and OIDC token validation in a Node.js service (signature, audience, expiry, issuer)
- Tenant boundary checks in multi-tenant admin APIs
- Building audit trails that link login events to subsequent privileged actions

## Source

- Issue on the web: https://secpro.substack.com/p/257-from-sso-bypass-to-stolen-credentials
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a1699b69bad3669)
