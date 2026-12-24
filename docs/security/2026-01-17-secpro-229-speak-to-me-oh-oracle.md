---
title: "#229: Speak to Me, Oh Oracle!"
source: "SecPro"
date: 2026-01-17
topic: security
tags: [ransomware, malware, security-news, threat-landscape, research-papers]
link: "https://secpro.substack.com/p/229-speak-to-me-oh-oracle"
gmail_thread: "19bc814215c9cae2"
---

## Summary

SecPro's weekly issue built around its Clop / Oracle E-Business Suite feature (filed separately), plus news bytes, three industry newsletters and a ransomware-themed academic round-up. News covers a Mustang Panda espionage campaign using Venezuela-themed lures, continuing Clop extortion from the Oracle EBS breach, DeadLock ransomware that hides proxy details in Polygon smart contracts, a fake React2Shell proof-of-concept scanner that infects researchers, and VoidLink, a modular Linux malware framework aimed at cloud and container hosts. The research section covers how ransomware groups organise, entropy-based and unsupervised detection, federated detection across organisations, an anatomy of LockBit, and an air-gapped sandbox for analysing samples. Sponsor slots (mobile-app security webinar, executive digital-risk vendor) are left out. The web version is paywalled; the note is written from the email.

## Key takeaways

- Never run a "PoC" or "CVE scanner" from GitHub on a machine you care about: fake React2Shell scanners are being used to infect the security researchers who download them; read the code and run it in a disposable sandbox.
- Malware now targets cloud-native Linux specifically: VoidLink detects AWS, Azure, GCP and container environments, harvests credentials and uses loaders, implants, rootkits and plugins for stealthy persistence, so container and node hardening plus cloud credential hygiene matter.
- Attackers use public blockchains as resilient config stores: DeadLock reads proxy information from Polygon smart contracts, which can't be taken down like a C2 domain; it arrives via remote-access tools, deletes backups and renames files to `.dlock`.
- Entropy-based detection looks at how randomness changes over time across files, memory and network traffic to catch mass encryption that signature tools miss.
- Federated learning lets organisations train a shared ransomware detector without sharing raw data; on the RanSAP dataset it matched or beat centralised training.

## Links

### This week's article

- [Clip, Clop!](../security/2026-01-16-secpro-clip-clop-oracle-ebs.md) — The issue's feature on Clop's Oracle EBS zero-day campaign; see the separate note.

### News Bytes

- [Chinese-linked hackers target US entities with Venezuelan-themed malware](https://theprint.in/world/chinese-linked-hackers-target-us-entities-with-venezuelan-themed-malware/2828050) — Mustang Panda sent Venezuela-themed phishing ZIPs dropping malware built for long-term data theft; leftover artefacts helped attribution, impact unclear. (not read: from issue text)
- Oracle hack still generating ransom demands — Clop's mid-2025 Oracle EBS breach keeps producing extortion against hundreds of firms. (not read: link not resolved)
- [DeadLock ransomware abuses Polygon smart contracts](https://group-ib.com/blog/deadlock-ransomware-polygon-smart-contracts/) — Group-IB research on a ransomware family that fetches proxy details from Polygon smart contracts, deploys through remote tools, deletes backups and marks files `.dlock`. (not read: from issue text)
- [Malicious GitHub scanner targets researchers with React2Shell malware](https://www.scworld.com/brief/malicious-github-scanner-targets-cybersecurity-researchers-with-react2shell-malware) — A fake CVE-scanner script posing as a React2Shell tool, with weak obfuscation but sandbox and AV evasion and delayed execution. (not read: from issue text)
- [VoidLink: the cloud-native malware framework](https://research.checkpoint.com/2026/voidlink-the-cloud-native-malware-framework/) — Check Point's write-up of a modular Linux framework with loaders, implants, rootkits and plugins aimed at cloud and container environments. (not read: failed)
- [VoidLink weaponizing Linux infrastructure](https://blog.checkpoint.com/research/voidlink-the-cloud-native-malware-framework-weaponizing-linux-infrastructure/) — Companion analysis stressing its awareness of AWS, Azure, GCP and containers and its credential harvesting. (not read: from issue text)

### Into the blogosphere

- TCP #116: Starlink v. Iran, Agents Attack (Darwin Salazar) — Weekly digest on satellite internet in the Iran conflict, AI-driven scanning of AI infrastructure, leaked cybercrime data and CrowdStrike acquisitions. (not read: link not resolved)
- [Resilient Cyber Newsletter #62](https://resilientcyber.beehiiv.com/p/resilient-cyber-newsletter-62) — Chris Hughes on Netskope's IPO filing, AI-driven attacks and Black Hat takeaways, including identity threat detection playbooks. (not read: from issue text)
- Cyber Markets Brief #42: Google Unified Security, Forrester and Gartner on exposure management — Market brief on Google's unified security push and Gartner's new exposure-management platform category. (not read: link not resolved)

### This week's academia

- [Inside Ransomware Groups: An Analysis of Their Origins, Structures, and Dynamics](https://kar.kent.ac.uk/111891) — Phipps and Nurse (Computers & Security) use 500+ sources, including leaked chats, to build a framework for how groups such as Conti, LockBit and ALPHV form, organise, brand and run RaaS. (not read: from issue text)
- [A Computational Model for Ransomware Detection Using Cross-Domain Entropy Signatures](https://arxiv.org/abs/2502.10711) — Measures entropy deviations over time across file system, memory and network to separate encryption from benign activity, with low false positives reported. (not read: from issue text)
- [Unveiling Zero-Space Detection](https://arxiv.org/abs/2501.12811) — Unsupervised, multi-phase clustering plus ensemble framework for detecting ransomware in high-velocity environments across LockBit, Conti and REvil samples. (not read: from issue text)
- [Federated Cyber Defense: Privacy-Preserving Ransomware Detection Across Distributed Systems](https://arxiv.org/abs/2511.01583) — Federated learning on the RanSAP dataset matches or beats centralised training while keeping data local. (not read: from issue text)
- [Inside LockBit: Technical, Behavioral, and Financial Anatomy of a Ransomware Empire](https://arxiv.org/abs/2511.06429) — Reconstructs LockBit from leaked panel data, negotiation chats and blockchain analysis, mapped to MITRE ATT&CK and ransom payment flows. (not read: from issue text)
- [SAFARI: A Scalable Air-Gapped Framework for Automated Ransomware Investigation](https://arxiv.org/abs/2504.07868) — Open-source air-gapped analysis framework using automation, virtualisation and infrastructure-as-code to study samples such as WannaCry and LockBit safely. (not read: from issue text)

## Packages and tools

- [SAFARI](https://arxiv.org/abs/2504.07868) — Open-source air-gapped sandbox framework for reproducible ransomware analysis. · area: security

## Worth learning next

- Running untrusted code safely: disposable VMs or containers with no credentials, and why "security tools" from random repos are a common lure.
- Hardening Kubernetes nodes and cloud credentials (IMDS, short-lived tokens) against Linux malware like VoidLink.
- Behaviour-based detection (entropy, anomaly detection) as a complement to signature scanning.

## Source

- Issue on the web: https://secpro.substack.com/p/229-speak-to-me-oh-oracle
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19bc814215c9cae2)
