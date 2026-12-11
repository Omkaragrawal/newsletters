---
title: "#256: FortiBleed and the reuse of stolen firewall credentials"
source: "SecPro"
date: 2026-10-16
topic: security
tags: [incident-response, authentication, hashing, security-operations, vulnerability-management]
link: "https://secpro.substack.com/p/256-fortibleed-and-the-reuse-of-stolen"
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

## Worth learning next

- Review how your Node.js services store passwords (bcrypt, scrypt or Argon2 parameters) and how API keys and service credentials are rotated.
- Build detection for password spraying across accounts in your auth logs, not just per-account lockout.
