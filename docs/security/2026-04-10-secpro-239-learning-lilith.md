---
title: "#239: Learning Lilith"
source: "SecPro"
date: 2026-04-10
topic: security
tags: [security-news, supply-chain, malware, post-quantum, threat-landscape, ai-security]
link: "https://secpro.substack.com/p/129-learning-lilith"
gmail_thread: "19d78247890ec3e7"
---

## Summary

SecPro's weekly issue, built around a reader-chosen tool study of Lilith, an open-source C++ remote administration tool (covered in its own note). The news section covers APT28 hijacking DNS through vulnerable routers, the Iran-linked Handala group wiping tens of thousands of devices through Microsoft Intune with one stolen admin account, ClickFix paste-and-run social engineering as a leading way in, rising macOS infostealers, Vidar's return, the SparkCat mobile stealer that reads seed phrases from screenshots with OCR, the North Korean social-engineering compromise of the axios npm maintainer, trojanised copies of leaked Claude Code tooling on GitHub, and Iran-linked attacks continuing despite a ceasefire. The academic section leans on quantum risk to public-key crypto, AI helping attackers more than defenders, and AI-in-cloud misconfiguration risks. Links in the email are tracking redirects and the fetch budget had run out, so bullets are from the issue's text, with clean URLs found by title where possible.

## Key takeaways

- The axios npm compromise came from social engineering, not a code bug: North Korean actors used fake Teams/Slack meetings to take over a maintainer's account and publish malicious versions; pin and verify dependencies and treat maintainer accounts as high-value targets.
- One compromised admin identity can do malware-free mass damage: Handala issued remote wipes through Intune, so device-management and cloud admin roles need phishing-resistant MFA, approval for bulk actions and alerting on mass wipes.
- ClickFix-style "paste this command to fix it" lures now lead initial access and bypass traditional detection; user training plus blocking clipboard-to-shell execution paths matters.
- Leaked or popular developer tools are bait: trojanised Claude Code repos on GitHub carried infostealers, so install agents and CLIs only from official sources.
- Several papers argue post-quantum migration is urgent this decade; start with an inventory of where you use RSA and ECC (crypto agility).

## Links

### Investigative matters

- [What "Lilith" actually is](../security/2026-04-10-secpro-what-lilith-actually-is.md) — The issue's tool study; see the separate note.

### News bytes

- APT28 exploiting routers for DNS hijacking — Russia-linked APT28 abuses vulnerable routers to redirect DNS and run adversary-in-the-middle attacks that steal credentials and tokens. (not read: link not resolved)
- [Iran-linked Handala wipes devices via Intune](https://unit42.paloaltonetworks.com/handala-hack-wiper-attacks/) — A single compromised admin credential was enough to issue mass remote wipes through Microsoft Intune, with no malware involved. (not read: fetch limit)
- Paste-and-run attacks dominate initial access — ClickFix lures trick users into running commands from their clipboard and have become a leading entry vector. (not read: link not resolved)
- Mac infostealers surge with new obfuscation — Atomic Stealer and MacSync use AppleScript obfuscation and fake Homebrew prompts to steal credentials, wallets and Keychain data. (not read: link not resolved)
- Vidar infostealer returns with enhanced evasion — Vidar is back with better anti-analysis and browser injection after rival stealers were disrupted. (not read: link not resolved)
- SparkCat malware expands to Western targets — A mobile stealer that uses OCR to pull crypto seed phrases from screenshots now targets English speakers and uses code virtualisation. (not read: link not resolved)
- [Axios supply chain attack via social engineering](https://thehackernews.com/2026/04/unc1069-social-engineering-of-axios.html) — North Korean actors (UNC1069) hijacked an axios maintainer account through fake Teams/Slack interactions and published malicious npm versions. (not read: fetch limit)
- Claude Code leak weaponised with malware — Trojanised copies of leaked developer tooling with embedded infostealers spread through GitHub repositories. (not read: link not resolved)
- Rise of "espionage ecosystems" — APT groups combining AI, fileless malware and behavioural mimicry for long-term stealthy persistence. (not read: link not resolved)
- Iran-linked cyber operations persist despite ceasefire — Attacks on infrastructure and ICS environments continue independently of the military pause. (not read: link not resolved)

### Academia

- Quantum computers could crack cybersecurity systems before 2030 (Jacob Smith) — Research suggesting current public-key cryptography could be broken this decade, pushing urgent post-quantum migration. (not read: link not resolved)
- AI helped spark a quantum breakthrough impacting encryption — Reports on papers where AI assistance sped up quantum progress relevant to breaking encryption. (not read: link not resolved)
- Agentic AI and the cybersecurity risk landscape — Argues frontier AI may help attackers more than defenders in the near term, changing threat models. (not read: link not resolved)
- Integrating an AI-blockchain framework with Spider Monkey Optimization for IoMT security (Alatawi et al.) — A hybrid architecture for securing Internet of Medical Things deployments against breaches and unauthorised access. (not read: link not resolved)
- Cybersecurity governance under the Jordanian National Cyber Security Framework (MDPI) — Analysis of national governance structures, their gaps and how to improve them. (not read: link not resolved)
- Future directions in cyber security: trends, threats and strategic countermeasures (ResearchGate preprint) — Emerging threats from cloud, AI and digital transformation, with layered adaptive defences. (not read: link not resolved)
- AI-driven cybersecurity: offensive vs defensive advantage (Berkeley/industry briefing) — AI lowers the barrier for attackers more than for defenders, so defence orchestration needs automating. (not read: link not resolved)
- Cybersecurity implications of accelerated AI adoption in cloud systems (PDF) — AI-driven cloud deployments add misconfiguration, identity and attack-surface risks. (not read: link not resolved)
- Post-quantum security urgency: cryptographic transition challenges — Review of the scalability, interoperability and implementation hurdles in moving to quantum-resistant crypto. (not read: link not resolved)

## Packages and tools

- [axios](https://www.npmjs.com/package/axios) — Popular HTTP client whose maintainer account was hijacked to publish malicious versions. · area: http-networking
- [Lilith](https://github.com/werkamsus/lilith) — Open-source C++ remote administration tool studied for how RATs and C2 work. · area: security
- [Metasploit](https://github.com/rapid7/metasploit-framework) — Mainstream penetration-testing framework suggested as the beginner-friendly alternative. · area: security
- [Microsoft Intune](https://learn.microsoft.com/en-us/mem/intune/) — Device management service abused for mass remote wipes. · area: devops-infra

## Worth learning next

- Lock down npm installs in CI (lockfiles, `npm ci`, provenance checks, delayed adoption of new versions) after the axios incident.
- Add approval and alerting for bulk destructive admin actions in your own cloud accounts (AWS IAM, device management).

## Source

- Issue on the web: https://secpro.substack.com/p/129-learning-lilith
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19d78247890ec3e7)
