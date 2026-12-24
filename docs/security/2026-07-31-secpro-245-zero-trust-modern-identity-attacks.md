---
title: "#245: Applying Zero Trust to Modern Identity Attacks"
source: "SecPro"
date: 2026-07-31
topic: security
tags: [zero-trust, authentication, authorization, phishing, incident-response]
link: "https://secpro.substack.com/p/245-applying-zero-trust-to-modern"
gmail_thread: "19fb9059b3c32d36"
---

## Summary

Part 1 of a two-part piece that uses the Transport for London and Marks & Spencer attacks,
both of which started with social engineering and stolen identities rather than exploits,
to explain how NIST SP 800-207 Zero Trust Architecture is meant to work. It stresses that
Zero Trust is an architecture and a set of principles, not a product, and that it does not
prevent phishing or help-desk resets. Instead it assumes compromise and makes every access
request a fresh policy decision based on identity, device posture, behaviour and context, so
stolen credentials no longer buy free movement. Part 2 is to cover lateral movement, least
privilege, monitoring and incident response.

## Key takeaways

- Treat authentication as one input to an access decision, not the moment trust begins:
  a valid password from an unmanaged device, odd location or a sudden admin request should
  still be restricted, stepped up or denied.
- NIST's three logical parts: the Policy Engine decides (identity, device posture,
  location, behaviour, risk tolerance), the Policy Administrator issues or withholds the
  session credentials, and the Policy Enforcement Point allows or blocks each connection.
- Decisions are not permanent; policy can be re-evaluated during a live session as new
  signals arrive, which makes long identity-based intrusions harder to sustain.
- Zero Trust is about reducing attacker freedom and impact, not guaranteeing prevention;
  selling MFA, SDN or an identity platform alone as "Zero Trust" misses the point.
- Public incident analyses must separate confirmed facts, official statements and informed
  inference, because full forensics are rarely published.

## Links

- [#243: The Entrepreneurial Adversary](https://secpro.substack.com/p/243-the-entrepreneurial-adversary) — Earlier issue on the TfL attack: AI shortens the time to gain offensive skill, so how sophisticated an attack is says little about who is behind it. See the [note](2026-07-17-secpro-243-entrepreneurial-adversary.md).
- [#244: Comparing Two Modern UK Cyber Attacks](https://secpro.substack.com/p/244-comparing-two-modern-uk-cyber) — Earlier issue comparing TfL and M&S: both began with social engineering and compromised identities, including via help desks, then used legitimate admin tools. See the [note](2026-07-24-secpro-244-comparing-two-uk-cyber-attacks.md).
- [NIST SP 800-207: Zero Trust Architecture](https://csrc.nist.gov/pubs/sp/800/207/final) — The 2020 NIST publication defining Zero Trust: no implicit trust from network location or ownership, protection per resource, and separate authentication and authorisation of users and devices before each session.
- [Protecting your Identity with a Zero Trust Mindset](https://secpro.substack.com/p/protecting-your-identity-with-a-zero) — Older SecPro post arguing identity is now the main perimeter and recommending layered controls: strong MFA, passwordless sign-in, conditional access and privileged identity management.

## Worth learning next

- Implementing context-aware authorisation in a Node.js backend: device and risk signals in
  middleware, short-lived tokens and step-up auth for sensitive actions.
- Hardening help-desk and account-recovery flows, the entry point in both incidents.

## Source

- Issue on the web: https://secpro.substack.com/p/245-applying-zero-trust-to-modern
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19fb9059b3c32d36)
