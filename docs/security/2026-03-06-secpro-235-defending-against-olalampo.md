---
title: "#235: Defending Against Olalampo"
source: "SecPro"
date: 2026-03-06
topic: security
tags: [threat-actors, threat-landscape, geopolitics, phishing, oauth, security-leadership]
link: "https://secpro.substack.com/p/235-defending-against-olalampo"
gmail_thread: "19cc451a7bd978c6"
---

## Summary

A weekly SecPro digest framed around the Iran conflict: the editor argues that cyber operations are now an extension of geopolitical competition, with state groups, proxies and opportunistic criminals all using DDoS, wipers, credential phishing and influence operations against civilian infrastructure and companies, not only military targets. The lead pieces are a write-up of Operation Olalampo (a MuddyWater espionage campaign analysed by Group-IB) and the "5 key learnings" post on the Iranian crisis. News items cover vendor and government briefs on Iranian activity, Microsoft's OAuth redirect abuse research, Cloudflare's 2026 threat report and pro-Russian DDoS; the blog section covers running security as a portfolio, the Copilot confidential-email bug and security leadership choices.

## Key takeaways

- OAuth flows themselves can be the phishing vector: attackers craft sign-in links that make a legitimate identity provider redirect the victim to attacker infrastructure, so "check the domain in the link" advice stops working.
- State-aligned groups like MuddyWater keep evolving infrastructure but still rely on phishing plus custom malware, so email and endpoint basics remain the main defence.
- Cloudflare's 2026 report describes an "industrialised" threat landscape: AI-assisted reconnaissance, deepfake identity fraud and record-size DDoS, with attackers shifting from breaking in to logging in through legitimate SaaS and cloud services.
- During a regional conflict, government advice converges on a "shields up" posture: more monitoring, fewer exposed services, fast patching and DDoS readiness.
- An AI assistant that summarised emails labelled confidential shows that sensitivity labels only protect data if every AI integration actually honours them.
- Security budgets get more support when run like an investment portfolio with measurable risk reduction than as a growing pile of tools.

## Links

### This week's articles

- [Operation Olalampo: Indicators of Compromise, Mitigation Strategies, and Implications for the 2026 Threat Landscape](https://secpro.substack.com/p/operation-olalampo-indicators-of) — SecPro's write-up of Group-IB's analysis of Operation Olalampo, an espionage campaign attributed to the Iranian state-linked group MuddyWater against government, telecom and infrastructure targets, with indicators and mitigations. (not read: fetch limit)
- [5 Key Learnings concerning the Iranian Crisis](https://secpro.substack.com/p/5-key-learnings-concerning-the-iranian) — Five short theses on what the Iran conflict means for cyber defenders; filed as its own note: [5 Key Learnings concerning the Iranian Crisis](2026-03-06-secpro-5-key-learnings-iranian-crisis.md).

### News Bytes

- [OAuth redirection abuse enables phishing and malware delivery (Microsoft Security Blog)](https://www.microsoft.com/en-us/security/blog/2026/03/02/oauth-redirection-abuse-enables-phishing-malware-delivery/) — Microsoft describes links that start a silent OAuth sign-in with deliberately invalid parameters, so the real Microsoft or Google login errors out and redirects the browser to an attacker site for phishing or a malware download, without stealing any token. (summary from Malwarebytes' coverage of the post)
- [Threat Brief: Escalation of Iranian Cyber Activity (Unit 42)](https://unit42.paloaltonetworks.com/iranian-cyberattacks-2026/) — Palo Alto Networks warns that the conflict is driving more Iranian-linked operations, including vishing that impersonates government officials and credential harvesting in the Middle East and allied countries. (not read: fetch limit)
- [SentinelOne Intelligence Brief: Iranian Cyber Activity Outlook](https://www.sentinelone.com/blog/sentinelone-intelligence-brief-iranian-cyber-activity-outlook) — Outlook on likely Iranian responses: disruptive attacks, espionage and proxy hacktivism, with possible targeting of Western infrastructure. (not read: fetch limit)
- [What Defenders Need to Know About Iran's Cyber Capabilities (Check Point Research)](https://blog.checkpoint.com/research/what-defenders-need-to-know-about-irans-cyber-capabilities) — Technical overview of Iran's APT groups, influence operations and destructive malware, with known tools, patterns and likely next tactics. (not read: fetch limit)
- [Introducing the 2026 Cloudflare Threat Report](https://blog.cloudflare.com/2026-threat-report) — Cloudflare's annual report on how generative AI and automation let criminals scale: AI-assisted reconnaissance, deepfake identity fraud and DDoS attacks at record bandwidth. (not read: fetch limit)
- [Cloudflare warns state-backed hackers are weaponizing legitimate enterprise ecosystems (ITPro)](https://www.itpro.com/security/cyber-attacks/cloudflare-warns-state-backed-hackers-are-weaponizing-legitimate-enterprise-ecosystems-as-living-off-the-land-attacks-surge) — Coverage of the same report's finding that nation-state actors use legitimate cloud and SaaS services for command and control, plus North Korean operators using deepfakes to get hired as insiders. (not read: fetch limit)
- [UK businesses told to brace cyber defences amid Iran conflict risk (The Register)](https://www.theregister.com/2026/03/02/ncsc_security_iran/) — Report on the UK NCSC's guidance that hacktivists and state-aligned actors may step up DDoS and defacement, and that organisations should strengthen defences now; the issue linked the NCSC warning itself. (not read: fetch limit)
- [Russian DDoS: what's the threat to businesses? (ITPro)](https://www.itpro.com/security/cyber-attacks/russian-ddos-whats-the-threat-to-businesses) — On pro-Russian groups such as NoName057(16) sustaining volunteer-botnet DDoS campaigns against organisations in NATO countries. (not read: fetch limit)
- [Cyber advisory: increased cyber risk amid US-Israel-Iran escalation (Sophos)](https://www.sophos.com/blog/cyber-advisory-increased-cyber-risk-amid-u-s-israel-iran-escalation) — Sophos X-Ops warns of retaliatory activity from Iran-affiliated groups and recommends heightened monitoring and a "shields up" posture. (not read: fetch limit)

### Into the blogosphere

- Run Cyber Like a Portfolio or Get Treated Like a Cost Center (Geoff Hancock) — Argues for allocating security budgets like an investment portfolio, balancing risk reduction and measurable outcomes and justifying spend in financial terms, instead of buying more tools. (not read: failed)
- CTO at NCSC Summary: week ending March 1st (Ollie Whitehouse) — Weekly defender digest; the highlight is a government advisory on exploitation of Cisco Catalyst SD-WAN, urging compromise checks and urgent patching. (not read: failed)
- [Microsoft says bug causes Copilot to summarize confidential emails (BleepingComputer)](https://www.bleepingcomputer.com/news/microsoft/microsoft-says-bug-causes-copilot-to-summarize-confidential-emails/) — Background on the bug behind Gerry Kennedy's piece "The Copilot Email Bug Is the Kraken", which argues it shows how AI assistants inside enterprise mail can expose legal or corporate secrets when governance is weak. (not read: fetch limit)
- Security Check-In: Quick Hits (Rod Trent) — Roundup of malware spread through gaming utilities, a LexisNexis data breach and crypto threats, with advice to install software only from verified sources. (not read: failed)
- The Choices We Make (Michael Corn) — Reflection on how early decisions about assessments, risk priorities and culture shape a security programme's long-term resilience, and how avoided decisions become systemic gaps. (not read: failed)

## Packages and tools

- [Microsoft 365 Copilot](https://www.microsoft.com/en-us/microsoft-365/copilot) — AI assistant in Microsoft 365 whose bug summarised emails marked confidential. · area: ai-llm

## Worth learning next

- OAuth 2.0 redirect URI validation and error-redirect behaviour in the identity providers your backend uses.
- Data-loss controls for LLM features: making sure sensitivity labels and access checks apply before content reaches the model.
- DDoS readiness for public APIs (edge rate limiting, WAF rules, origin shielding).

## Source

- Issue on the web: https://secpro.substack.com/p/235-defending-against-olalampo
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19cc451a7bd978c6)
