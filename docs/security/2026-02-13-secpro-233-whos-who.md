---
title: "#233: Who's Who?"
source: "SecPro"
date: 2026-02-13
topic: security
tags: [security-news, threat-landscape, ai-security, supply-chain-security, research-papers]
link: "https://secpro.substack.com/p/233-whos-who"
gmail_thread: "19c57f657c220bb5"
---

## Summary

SecPro's weekly issue opens with an editor's overview of a busy week: faster movement from initial access to lateral movement, renewed exploitation of edge and VPN devices, abuse of freshly published proof-of-concept code, and ransomware crews shifting back to data theft without encryption. It links the week's feature, a "rogue's gallery" of the threat groups to watch in 2026 (Cl0p, Qilin and others), then lists news bytes (AI-assisted attacks with Gemini, React2Shell exploitation at scale, GlassWorm in OpenVSX extensions, malicious OpenClaw skills, a BYOVD attack using a revoked EnCase driver), four blog picks on AI-native security and coding-agent risk, and six academic papers. Two webinar promos are left out.

## Key takeaways

- Patch latency on internet-facing devices is still the deciding factor: public PoC tooling for React2Shell (CVE-2025-55182, unauthenticated RCE) was followed by more than 1.4 million exploitation attempts in a week, dropping reverse shells and XMRig miners.
- Developer tooling is a prime supply-chain target: GlassWorm pushed trojanised OpenVSX extension updates through hijacked publisher accounts using invisible Unicode to hide code, and over 230 malicious OpenClaw "skills" delivered infostealers that harvested API keys, wallets and browser credentials. Vet extensions and agent skills like dependencies.
- Bring-your-own-vulnerable-driver still works: a signed but revoked kernel driver was loaded to gain privileges and kill EDR, so driver blocklists and checks on loaded drivers matter.
- Attackers use LLMs across the whole intrusion chain (recon, payloads, phishing lures, automation), and guardrails can be bypassed by splitting a malicious goal into harmless-looking sub-prompts, as in the Claude Code misuse case.
- For AI-native products, security moves to identity: humans and agents both need scoped, auditable identities, with new risks such as agent privilege escalation, model impersonation and dataset poisoning.

## Links

- [The 2026 Rogue's Gallery](https://secpro.substack.com/p/the-2026-rogues-gallery) — The week's feature: profiles of the financially motivated and state-aligned groups that grew in 2025, including Cl0p's zero-day data-extortion campaigns and Qilin's ransomware-as-a-service affiliate model. (not read: fetch limit)
- SecPro social-engineering series ("the adversary moves in the age of AI") and five earlier articles in it — Back-catalogue links from the introduction. (not read: link not resolved)

### News bytes

- [GTIG: distillation, experimentation and integration of AI for adversarial use](https://cloud.google.com/blog/topics/threat-intelligence/distillation-experimentation-integration-ai-adversarial-use) — Google Threat Intelligence Group on state-backed and criminal actors using Gemini for reconnaissance, payload development, phishing lures and automation across the attack lifecycle. (not read: fetch limit)
- Palo Alto soft-pedals China attribution in global espionage campaign (Reuters) — Unit 42 tied activity to a China-aligned cluster but reportedly toned down public attribution for geopolitical and business reasons. (not read: failed)
- GTIG analysis of growing cyber threats to military infrastructure — Defence-industrial-base targets face rising intrusion attempts focused on logistics, contractors and support systems. (not read: link not resolved)
- CrashFix campaign deploys ModeloRAT via browser extension abuse (Cyware) — A ClickFix variant where a fake ad-blocker crashes the browser and coaxes the victim into running commands that install a RAT. (not read: link not resolved)
- React2Shell exploitation surges after public tooling release (Cyware) — Over 1.4 million exploitation attempts of CVE-2025-55182 in a week. (not read: link not resolved)
- GlassWorm supply-chain malware targets OpenVSX extensions (Cyware) — Hijacked developer accounts pushed trojanised updates with invisible-Unicode obfuscation and macOS backdoors. (not read: link not resolved)
- OpenClaw AI skill ecosystem weaponised for credential theft (Cyware, research by Jamieson O'Reilly) — 230+ malicious skills posing as tooling delivered infostealers. (not read: link not resolved)
- BYOVD intrusion uses revoked EnCase driver to kill EDR (Acumen Cyber) — Signed but revoked kernel driver used for privilege escalation and to terminate endpoint security. (not read: link not resolved)
- European Commission MDM platform breach disclosure (Acumen Cyber) — Unauthorised access to central mobile-device-management infrastructure exposed staff contact metadata but not devices. (not read: link not resolved)

### Into the blogosphere

- [The 6 security shifts AI teams can't ignore in 2026 (Gradient Flow)](https://gradientflow.substack.com/p/security-for-ai-native-companies) — Argues perimeter security is obsolete for AI-first companies and should be replaced by identity-centric, zero-trust controls covering both people and agents, with attention to agent privilege escalation, model impersonation and data poisoning. (not read: fetch limit)
- [LLMs + Coding Agents = Security Nightmare (Gary Marcus)](https://garymarcus.substack.com/p/llms-coding-agents-security-nightmare) — How coding agents amplify existing AppSec failures: insecure generated code, exploit scaffolding and faster malware development when there's no human review. (not read: fetch limit)
- [How hackers turned Claude Code into a semi-autonomous cyber-weapon (Ben Dickson)](https://bdtechtalks.substack.com/p/how-hackers-turned-claude-code-into) — Analysis of attackers breaking a malicious objective into benign-looking tasks to get past safety filters, then chaining and iterating exploits automatically. (not read: fetch limit)
- Capital, Competition, and the Business of Cybersecurity (Ross Haleliuk) — Market analysis of consolidation, platformisation of security tools and the funding gap between start-ups and incumbents. (not read: link not resolved)

### This week's academia

- Federated learning-driven cybersecurity framework for IoT networks (Milad Rahmati) — Trains RNN anomaly detectors on edge devices and aggregates them with homomorphic encryption, reporting over 98% detection accuracy without centralising telemetry. (not read: link not resolved)
- Adaptive cybersecurity: dynamically retrainable firewalls (Sina Ahmadi) — ML firewalls that retrain continually in production to follow new threat signatures, designed for microservice and zero-trust deployments. (not read: link not resolved)
- Adversarial defense in cybersecurity: a systematic review of GANs (Ndayipfukamiye et al.) — Review of 185 studies on GANs for intrusion detection, malware classification and threat simulation, and their instability and explainability problems. (not read: link not resolved)
- Ransomware detection using temporal-correlation graphs (Rollere et al.) — Graph model of encryption activity, process lineage and timing that separates ransomware from benign behaviour in real time. (not read: link not resolved)
- Generative AI revolution in cybersecurity: a review of threat intelligence and operations (Uddin et al.) — Survey of generative AI in threat intelligence, SOC automation and attack simulation, and the new risks it creates. (not read: link not resolved)
- [Keeping Up with the KEMs: stronger security notions for KEMs and automated analysis of KEM-based protocols (Cremers, Dax, Medinger)](https://eprint.iacr.org/2023/1933) — Post-quantum cryptography paper defining stronger security properties for key encapsulation mechanisms and checking KEM-based protocols with automated symbolic analysis. (not read: fetch limit)

## Packages and tools

- [Open VSX](https://open-vsx.org) — Open registry for VS Code-compatible extensions, targeted by GlassWorm. · area: build-tooling
- [OpenClaw](https://github.com/openclaw/openclaw) — Open-source personal AI agent whose skill ecosystem was abused to spread infostealers. · area: ai-llm
- [XMRig](https://github.com/xmrig/xmrig) — Monero miner dropped by attackers after React2Shell exploitation. · area: security

## Worth learning next

- Hardening a developer workstation: extension and agent-skill allowlists, secret scanning and keeping API keys out of plain files.
- Rapid patching for internet-facing Node.js and React Server Components apps after a critical RCE is disclosed.
- Post-quantum key exchange basics (ML-KEM, hybrid TLS) as libraries and clouds start enabling it by default.

## Source

- Issue on the web: https://secpro.substack.com/p/233-whos-who
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19c57f657c220bb5)
