---
title: "#237: Taking Stock with Flashpoint"
source: "_secpro (Packt)"
date: 2026-03-20
topic: security
tags: [security-news, security-operations, queueing-theory, apt, kubernetes-security, prompt-injection]
link: "https://secpro.substack.com/p/237-taking-stock-with-flashpoint"
gmail_thread: "19d0c33fed67665f"
---

## Summary

The weekly _secpro digest. The editor's note frames the cyber activity around the Iran conflict as an extension of geopolitics: DDoS, wiper malware, credential phishing and influence operations aimed at civilian infrastructure, banks and companies as well as governments. A featured piece argues a SOC is a queueing system whose real bottleneck is alert wait time before anyone investigates. The issue points to its Flashpoint threat-report review and a MuddyWater espionage campaign, then lists news (record DDoS botnets taken down, the DarkSword iOS exploit kit, a 15-year-old proxy botnet dismantled, Vidar infostealer via hacked sites, Red Canary and Unit 42 briefs) and five older blog classics on DevSecOps, Kubernetes hardening, AI API security, AI in security and analyst firms.

## Key takeaways

- Treat the SOC as a queue: when alert arrival rate exceeds analyst capacity, wait time grows sharply, so track cycle time, wait time by severity and analyst utilisation to see whether people, process or the operating model is the bottleneck.
- The Aisuru and Kimwolf Mirai-derived botnets behind a record 31.4 Tbps DDoS burst were disrupted, and operators are moving towards decentralised command-and-control using blockchain-based DNS.
- The SocksEscort proxy network ran on about 369,000 infected IoT and home-office devices for 15 years and sold access for credential stuffing and fraud, a reminder that cheap routers are attack infrastructure.
- Fake browser-update prompts on hacked sites still work as initial access for infostealers such as Vidar.
- When building features on AI APIs, plan for prompt injection and data leakage from the start (Rami McCarthy's guide).

## Links

### Featured

- [The Queue is the Breach (Prophet Security)](https://resources.prophetsecurity.ai/ebook-the-queue-is-the-breach) — Jon Hencinski's e-book on SOC operational maths: alert cycle time, wait time per severity and utilisation. (not read: fetch limit)

### This week's articles

- [On Flashpoint's "2026 Global Threat Intelligence Report"](https://secpro.substack.com/p/on-flashpoints-2026-global-threat) — The _secpro review of Flashpoint's report on converged, AI-driven threats (filed as its own note).
- [Operation Olalampo (Group-IB)](https://group-ib.com/blog/muddywater-operation-olalampo) — Group-IB's analysis of the MuddyWater campaign against Middle East government, telecom and infrastructure targets using phishing and custom malware. (not read: fetch limit)

### News bytes

- [Aisuru and Kimwolf DDoS botnets disrupted (SecurityWeek)](https://www.securityweek.com/aisuru-and-kimwolf-ddos-botnets-disrupted-in-international-operation/) — International operation against the Mirai-derived botnets behind record 31.4 Tbps attacks. (not read: fetch limit)
- [DarkSword iOS exploit kit (The Hacker News)](https://thehackernews.com/2026/03/darksword-ios-exploit-kit-uses-6-flaws.html) — A six-flaw exploit chain via Safari used for fast data theft from iPhones by suspected state-linked operators. (not read: fetch limit)
- SocksEscort proxy botnet takedown — A Linux malware proxy network on about 369,000 IoT and SOHO devices dismantled. (not read: link not resolved)
- Hacked sites deliver Vidar infostealer — Fake browser updates and drive-by downloads on compromised websites. (not read: link not resolved)
- AI and browser threat trends in 2026 (Red Canary) — Telemetry on about 110,000 threats showing attackers targeting browsers and using AI for phishing and post-exploitation. (not read: link not resolved)
- Iran-linked cyber escalation threat brief (Unit 42) — Rising activity against critical infrastructure and enterprises tied to the conflict. (not read: link not resolved)

### Into the blogosphere

- Security for high-velocity engineering (Jason Chan) — Embedding security in fast deployment pipelines with threat-informed design and automation. (not read: link not resolved)
- Keep hackers out of your Kubernetes cluster with these 5 simple tricks (Christophe Tafani-Dereeper) — Hardening RBAC, container escape paths and network exposure. (not read: link not resolved)
- [How to securely build product features using AI APIs (tl;dr sec)](https://tldrsec.com/p/securely-build-product-ai-machine-learning) — Rami McCarthy on prompt injection, data leakage and defensive patterns when calling AI APIs. (not read: fetch limit)
- AI and machine learning in cybersecurity (Clint Gibler) — Overview of AI/ML in offence and defence, with its limits. (not read: link not resolved)
- Gartner, Forrester and cybersecurity: a deep dive (Ross Haleliuk) — How analyst firms shape vendor selection and strategy. (not read: link not resolved)

## Worth learning next

- Apply Little's Law (queue length = arrival rate x wait time) to your on-call alert flow and find where wait time grows.
- Review your Kubernetes RBAC for over-broad service accounts, one of the most common attack paths.

## Source

- Issue on the web: https://secpro.substack.com/p/237-taking-stock-with-flashpoint
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19d0c33fed67665f)
