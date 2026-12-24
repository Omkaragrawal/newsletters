---
title: "#234: What is Olalampo?"
source: "SecPro"
date: 2026-02-27
topic: security
tags: [threat-landscape, ransomware, malware, security-operations, ai-security]
link: "https://secpro.substack.com/p/234-what-is-olalampo"
gmail_thread: "19ca04508a9045d4"
---

## Summary

The weekly SecPro roundup. The editor's framing: 2026 attacks are getting faster and more autonomous (agentic AI planning multi-stage intrusions, AI-assisted recon, lateral movement within minutes), yet most breaches still come through stolen credentials, third-party access and unpatched systems. The issue points to the companion deep dive on MuddyWater's Operation Olalampo, lists AI SOC practices from a practitioner panel, and rounds up the big annual threat reports (CrowdStrike, IBM X-Force, GuidePoint GRIT, Panorays) plus four 2026 prediction pieces.

## Key takeaways

- CrowdStrike's 2026 data puts average attacker breakout (initial access to lateral movement) at about 29 minutes, with some cases under a minute; detection and response that takes hours is already too late.
- Identity is the main attack surface: credential abuse, trusted access paths and third-party compromise beat malware as initial access, so MFA, least privilege and partner access reviews give more than another endpoint tool.
- For an AI SOC: feed it low and medium alerts too, demand consistent reasoning across shifts, stop suppressing detection rules for volume, keep humans approving remediation, and run it in parallel with the existing team for weeks before trusting it.
- Ransomware keeps hitting sectors where downtime forces payment; in GuidePoint's 2025 data manufacturing led with 1,060 victims and legal-sector victims rose 132%.
- Despite AI-assisted attacks, IBM finds basic gaps (unpatched systems, weak credential hygiene) still behind many incidents: fundamentals stay the highest-return work.

## Links

### This week's article

- [Operation Olalampo (SecPro deep dive)](https://secpro.substack.com/p/muddywater-operation-olalampo) — The companion post on MuddyWater's MENA espionage campaign: macro-laden Excel lures, GhostFetch/GhostBackDoor/HTTP_VIP/CHAR malware and Telegram-based C2. See the note [MuddyWater: Operation Olalampo](2026-02-27-secpro-muddywater-operation-olalampo.md).

### News Bytes

- [Agentic AI: The 2026 threat multiplier reshaping cyberattacks (Barracuda)](https://blog.barracuda.com/2026/02/27/agentic-ai--the-2026-threat-multiplier-reshaping-cyberattacks) — Argues that agentic AI lets attackers plan, adapt and persist through multi-stage attacks without a human driving each step, raising both speed and scale. (not read: fetch limit)
- [2026 CrowdStrike Global Threat Report: AI accelerates adversaries and reshapes the attack surface](https://www.crowdstrike.com/en-us/press-releases/2026-crowdstrike-global-threat-report/) — Report highlights (the issue linked the findings blog by Adam Meyers; the press release stands in): adversaries favour trusted access paths, cross-domain movement and malware-free intrusions, increasingly helped by AI. (not read: fetch limit)
- [Ransomware trends by industry: 2026 Ransomware & Cyber Threat Report (GuidePoint)](https://www.guidepointsecurity.com/blog/ransomware-trends-by-industry-2026-ransomware-cyber-threat-report/) — Manufacturing had the most ransomware victims in 2025 (1,060, about 14% of the total); the top five sectors (manufacturing, technology, retail/wholesale, healthcare, legal) kept their 2024 order, legal victims jumped from 196 to 455, and Akira led in four of the five.
- [Cyber threat landscape 2026: emerging risks (Panorays)](https://panorays.com/blog/cyber-threat-landscape-2026-emerging-risks/) — Third-party ecosystems and supply chains as the growing attack surface, with identity compromise through partners as a key risk. (not read: fetch limit)
- [CrowdStrike says attackers are moving through networks in under 30 minutes (TechRadar)](https://www.techradar.com/pro/security/crowdstrike-says-attackers-are-moving-through-networks-in-under-30-minutes) — News coverage of the 29-minute average breakout time and sub-minute outliers, driven by AI-assisted recon and credential abuse. (not read: fetch limit)
- [IBM 2026 X-Force Threat Index](https://newsroom.ibm.com/2026-02-25-ibm-2026-x-force-threat-index-ai-driven-attacks-are-escalating-as-basic-security-gaps-leave-enterprises-exposed) — IBM's annual index: AI-driven attacks are escalating while unpatched systems and poor credential management still leave enterprises exposed. (not read: fetch limit)
- [MuddyWater Operation Olalampo (Group-IB)](https://group-ib.com/blog/muddywater-operation-olalampo) — The original research: updated MuddyWater malware and Telegram-based command infrastructure against regional organisations. (not read: fetch limit)

### Into the blogosphere

- [Cybersecurity predictions for 2026 (Frankly Speaking)](https://franklyspeaking.substack.com/p/cybersecurity-predictions-for-2026) — Predicts tighter security budgets, tool consolidation and AI automation replacing single-tool "babysitter" roles with generalists, and AI spend pulling money from classic security. (not read: fetch limit)
- [SACR Cybersecurity 2026 Outlook (Software Analyst Cyber Research)](https://softwareanalyst.substack.com/p/sacr-cybersecurity-2026-outlook) — Industry outlook across security platforms, identity, SecOps, M&A and AI-driven defence, and where investment is concentrating. (not read: fetch limit)
- [Cybersecurity Trends for 2026 (Trust in Digital Life)](https://david275.substack.com/p/cybersecurity-trends-for-2026) — Practitioner panel predictions on AI-driven attacks, changing threat actors, regulation and the complexity of defending cloud and AI estates. (not read: fetch limit)
- [The 6 security shifts AI teams can't ignore in 2026 (Gradient Flow)](https://gradientflow.substack.com/p/security-for-ai-native-companies) — How AI-native companies must move from static security models to ones built for autonomous agents acting inside enterprise systems: identity, data integrity, governance and a wider attack surface. (not read: fetch limit)

## Worth learning next

- Identity-first security for backend services: short-lived credentials, workload identity and auditing third-party access.
- What "breakout time" means for your alerting: which signals (new admin sessions, unusual service-account use) you could act on within 30 minutes.
- Guardrails for AI agents with production access: scoped permissions and human approval for destructive actions.

## Source

- Issue on the web: https://secpro.substack.com/p/234-what-is-olalampo
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19ca04508a9045d4)
