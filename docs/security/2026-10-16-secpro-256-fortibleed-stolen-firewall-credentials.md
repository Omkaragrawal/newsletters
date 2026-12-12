---
title: "#256: FortiBleed and the reuse of stolen firewall credentials"
source: "SecPro"
date: 2026-10-16
topic: security
tags: [incident-response, authentication, hashing, security-operations, vulnerability-management]
link: "https://secpro.substack.com/p/256-fortibleed-and-the-reuse-of-stolen"
gmail_thread: "1a1458f147cbf5d3"
---

## Summary

This technical analysis looks at FortiBleed, an ongoing credential-compromise and access-broker operation against exposed FortiGate firewalls and SSL VPN gateways, described in an FBI and US Secret Service advisory and in CloudSEK research into an exposed attacker directory. Fortinet says it is not a newly disclosed vulnerability, so the core problem is not finding a patch but working out which credentials were exposed, whether they still work and what attackers did with them. The article walks through the workflow: validating stolen credentials, offline cracking with distributed tooling, internal directory reconnaissance and Kerberos attacks, and persistence through extra admin accounts and API keys. It ends with suggested log correlations and recovery priorities, stressing that patching, invalidating credentials and investigating follow-on access are three separate outcomes.

## Key takeaways

- Credential stuffing (reused pairs) and password spraying (few passwords across many accounts) look different in logs; per-account failure thresholds can miss a spray, so analyse across identities, sources and time.
- Offline cracking runs against a stolen hash, so account lockout does not help; salts stop precomputation but only slow, expensive hashing (such as PBKDF2) raises the cost per guess.
- After a FortiOS upgrade, admin passwords may stay in the old hash format until each admin logs in, and a legacy hash can be retained, so a firmware version check does not prove migration.
- MFA can stop a cracked password from logging in, but it does not undo password reuse elsewhere.
- Kerberoasting targets service-account tickets and AS-REP roasting targets accounts without pre-authentication; both allow offline password guessing.
- Attackers persist through added admin accounts and API keys, so a human password reset does not revoke automation credentials; review every account and key for an owner and purpose.
- Correlate gateway logins with VPN address assignment and directory events rather than trusting traffic because it comes from an internal address.

## Links

- [FBI and US Secret Service: FortiBleed operations continue targeting exposed systems](https://www.ic3.gov/CSA/2026/261006.pdf) — Joint advisory from 6 October 2026 saying the FortiBleed credential-harvesting campaign has hit more than 86,000 internet-facing FortiGate firewalls and VPN gateways and can lead to lockouts or ransomware. It recommends restricting management access, killing sessions, resetting credentials, phishing-resistant MFA, reviewing configs and logs for unknown accounts and moving to PBKDF2 password storage.
- [CloudSEK: Inside the FortiBleed open directory](https://www.cloudsek.com/blog/inside-the-fortibleed-open-directory-a-technical-analysis-of-what-the-attacker-left-behind) — Analysis of files found on an exposed attacker server, arguing that FortiBleed is a credential operation rather than a software flaw. It also says headline victim counts are inflated, with only about 148 organisations confirmed as compromised.
- [Hashcat](https://hashcat.net/hashcat/) — Project page for the free, open-source password recovery tool, which supports hundreds of hash modes on CPU and GPU backends across Linux, Windows and macOS.
- [MITRE ATT&CK T1110.004: Credential stuffing](https://attack.mitre.org/techniques/T1110/004/) — ATT&CK entry on reusing username and password pairs leaked from other services, with targeted services, examples, mitigations and detections.
- [MITRE ATT&CK T1110.003: Password spraying](https://attack.mitre.org/techniques/T1110/003/) — ATT&CK entry on trying a few common passwords across many accounts to stay under lockout thresholds, with commonly targeted services and detection advice.
- [Fortinet: Analysis of reported credential compromise of FortiGate devices](https://www.fortinet.com/blog/psirt-blogs/analysis-of-reported-credential-compromise-of-fortigate-devices) — Fortinet's PSIRT post saying FortiBleed is not a new vulnerability but reuse of credentials from earlier incidents (FG-IR-26-060 and FG-IR-25-647) plus brute force against weak, MFA-less logins. It lists recovery steps: end sessions, reset credentials, enable MFA, upgrade, validate configs, check logs and restrict management access.
- [Hashtopolis server](https://github.com/hashtopolis/server) — Open-source client-server system that splits hashcat cracking jobs across many machines, with multi-user and group management.
- [Fortinet: Enforcing PBKDF2 for administrator accounts](https://community.fortinet.com/fortigate-3/technical-tip-enforcing-pbkdf2-as-hash-function-for-administrator-accounts-in-fortios-v7-2-11-and-later-220652) — Technical tip explaining that FortiOS 7.2.11, 7.4.8 and 7.6.1 hash admin passwords with PBKDF2, but older SHA256 hashes stay until each admin logs in or is reset, and can linger in a hidden old-password setting. It shows how to purge them and warns about lockout after a downgrade.
- [Impacket](https://github.com/fortra/impacket) — Fortra's open-source Python toolkit for building and parsing network packets, implementing SMB, Kerberos and MSRPC, with example tools often used in Active Directory attacks.
- [MITRE ATT&CK T1558.003: Kerberoasting](https://attack.mitre.org/techniques/T1558/003/) — ATT&CK entry on requesting service tickets for service principal names and cracking them offline to recover service account passwords.
- [MITRE ATT&CK T1558.004: AS-REP roasting](https://attack.mitre.org/techniques/T1558/004/) — ATT&CK entry on finding accounts without Kerberos pre-authentication and cracking their encrypted response data offline.

## Packages and tools

- [Hashcat](https://hashcat.net/hashcat/) — Fast open-source password recovery tool; named in the advisory as part of the FortiBleed cracking toolchain. · area: security
- [Hashtopolis](https://github.com/hashtopolis/server) — Distributes hashcat jobs across many cracking nodes. · area: security
- [Impacket](https://github.com/fortra/impacket) — Python library and scripts for SMB, Kerberos and MSRPC, used for directory reconnaissance and Kerberos roasting. · area: security

## Worth learning next

- Review how your Node.js services store passwords (bcrypt, scrypt or Argon2 parameters) and how API keys and service credentials are rotated.
- Build detection for password spraying across accounts in your auth logs, not just per-account lockout.

## Source

- Issue on the web: https://secpro.substack.com/p/256-fortibleed-and-the-reuse-of-stolen
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a1458f147cbf5d3)
