---
title: "#246: Beyond Threat Hunting"
source: "SecPro"
date: 2026-08-07
topic: security
tags: [ai-security, security-operations, zero-trust, prompt-injection, agent-security]
link: "https://secpro.substack.com/p/246-beyond-threat-hunting"
gmail_thread: "19fdd13535f432ab"
---

## Summary

The issue opens with takeaways from the previous piece on the TfL and Marks & Spencer attacks: both leaned on social engineering and stolen identities rather than new software bugs, and NIST's Zero Trust architecture is the frame for limiting the damage. The main essay covers how AI changes security operations (natural-language queries over SIEM data, LLMs that decode scripts and map behaviour to MITRE ATT&CK, ML that links weak signals across sources) and why the AI systems themselves now need securing. It introduces Google's Secure AI Framework (SAIF) as an extension of familiar controls, such as least privilege, defence in depth, Zero Trust and continuous monitoring, to models, data, prompts and agents across the whole lifecycle.

## Key takeaways

- An AI agent with broad permissions to databases or cloud accounts is a high-value target: give agents least privilege and authenticate, authorise and validate every request, even ones from internal systems.
- AI adds attack surfaces of its own: prompt injection, training-data poisoning, model inversion to extract sensitive data, and model theft.
- SAIF doesn't invent a new discipline; it applies existing controls across the AI lifecycle (secure design, protected training data, monitored inference, ongoing evaluation), much as DevSecOps moved security earlier.
- AI is a force multiplier in the SOC, not a replacement: maintenance jobs, deployments and emergency changes often look like attacks until a human adds business context.
- AI recommendations such as isolating a server need explainable evidence (attack graphs, timelines, links to raw telemetry) for analyst trust, audits and forensics.
- Identity is now the main attack surface; Zero Trust is an architectural approach that assumes the attacker is already inside, not a product.

## Links

- [TfL update on its cyber security incident](https://tfl.gov.uk/info-for/media/press-releases/tfl-provides-update-on-ongoing-cyber-security-incident) — Transport for London's statement on the attack the earlier issue analysed. (not read: fetch limit)
- [M&S cyber incident update](https://corporate.marksandspencer.com/media/press-releases/cyber-incident-further-update-0) — Marks & Spencer's statement on its incident, the second case study. (not read: fetch limit)
- [NIST SP 800-207: Zero Trust Architecture](https://csrc.nist.gov/pubs/sp/800/207/final) — NIST's definition of Zero Trust, which assumes identities, devices and networks may be compromised and limits trust per request. (not read: fetch limit)
- [Google Secure AI Framework (SAIF)](https://safety.google/safety/saif/) — Google's framework for building, deploying and operating AI systems securely across their lifecycle. (not read: fetch limit)

## Packages and tools

- [MITRE ATT&CK](https://attack.mitre.org/) — Knowledge base of attacker techniques that LLMs can map observed behaviour to · area: security

## Worth learning next

- Least-privilege design for LLM agents that call your backend APIs (scoped tokens, per-tool permissions, audit logs).
- Prompt injection defences and how to threat-model an agent with tool access.
- NIST 800-207 Zero Trust basics for service-to-service auth.

## Source

- Issue on the web: https://secpro.substack.com/p/246-beyond-threat-hunting
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19fdd13535f432ab)
