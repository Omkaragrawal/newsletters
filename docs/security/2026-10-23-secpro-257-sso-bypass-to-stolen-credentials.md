---
title: "#257: From SSO bypass to stolen credentials"
source: "SecPro"
date: 2026-10-23
topic: security
tags: [authentication, incident-response, vulnerability-management, secrets-management]
link: "https://secpro.substack.com/p/257-from-sso-bypass-to-stolen-credentials"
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

## Worth learning next

- Correct SAML and OIDC token validation in a Node.js service (signature, audience, expiry, issuer)
- Tenant boundary checks in multi-tenant admin APIs
- Building audit trails that link login events to subsequent privileged actions
