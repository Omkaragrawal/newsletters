---
title: "#232: Peering at the Rogue's Gallery..."
source: "_secpro (Packt)"
date: 2026-02-06
topic: security
tags: [security-news, threat-landscape, ransomware, ai-security, research-papers]
link: "https://secpro.substack.com/p/232-peering-at-the-rogues-gallery"
gmail_thread: "19c33e99e844e5a7"
---

## Summary

The weekly _secpro digest (issue 232). The editorial argues that AI now sits on both sides of security: defenders use it for detection and response, while attackers use it to scale phishing and speed up malware development, and regulators are pushing for model security, data provenance and supply-chain integrity. It points to the week's article on five threat groups, then lists eight news items (APT28's Office exploit, ESXi exploitation by ransomware, styled QR-code phishing, Hugging Face hosting Android malware, KONNI's AI-written backdoor, MuddyWater's RustyWater implant, the VoidLink cloud malware framework, and a fake ad-blocker that drops a RAT), three other security newsletters and six papers. The sponsored webinar is left out. Summaries come from the digest's own blurbs, because the pages could not be opened this pass.

## Key takeaways

- Patch windows keep shrinking: APT28 weaponised a newly disclosed Microsoft Office flaw (CVE-2026-21509) within days, and CISA confirmed ransomware gangs exploiting an ESXi sandbox-escape bug (CVE-2025-22225) for hypervisor-level compromise and mass VM encryption.
- Trusted developer platforms are delivery channels: attackers hosted thousands of credential-stealing Android APK variants on Hugging Face, and KONNI lured blockchain developers through Discord with AI-assisted PowerShell malware.
- Cloud-native malware is here: VoidLink is a modular Linux framework (Zig, Go and C) that understands Kubernetes and Docker and covers reconnaissance, credential harvesting and rootkits, so container hosts need runtime detection, not just image scanning.
- Phishing keeps adapting: stylised "fancy" QR codes look less suspicious and push credential theft onto phones, and a fake ad-blocker extension crashes the browser to trick users into running a PowerShell downloader (a "ClickFix"-style lure).
- Research picks: a scoping review of AI in offensive red teaming (470 records screened), a review of 185 studies on GANs for intrusion and malware detection that flags training instability and weak benchmarks, and a zero-trust paper on continuous authentication and least privilege.

## Links

### This week's article
- [The 2026 Rogue's Gallery](https://secpro.substack.com/p/the-2026-rogues-gallery) — Profiles of Cl0p, Qilin, Akira, CyberVolk and BQT.Lock and what to expect from them in 2026 (filed as its own note).

### News bytes
- [APT28 uses Microsoft Office CVE-2026-21509 in espionage campaigns](https://thehackernews.com/2026/02/apt28-uses-microsoft-office-cve-2026.html) — Russia-linked APT28 used weaponised documents exploiting a freshly disclosed Office flaw to run code and keep access on victim machines. (not read: fetch limit)
- [CISA: VMware ESXi flaw now exploited in ransomware attacks](https://www.bleepingcomputer.com/news/security/cisa-vmware-esxi-flaw-now-exploited-in-ransomware-attacks/) — Ransomware operators are using a high-severity ESXi sandbox-escape bug to take over hypervisors and encrypt many VMs at once. (not read: fetch limit)
- [Warning: "Fancy" QR codes are making quishing more dangerous](https://blog.knowbe4.com/warning-fancy-qr-codes-are-making-quishing-more-dangerous) — Styled, colourful QR codes lower users' suspicion and deliver phishing pages, raising mobile credential-theft success. (not read: fetch limit)
- [Hugging Face abused to spread thousands of Android malware variants](https://www.bleepingcomputer.com/news/security/hugging-face-abused-to-spread-thousands-of-android-malware-variants/) — Dropper apps pulled credential-stealing APK variants from Hugging Face repositories to target financial-services users. (not read: fetch limit)
- [KONNI targets developers with AI malware](https://research.checkpoint.com/2026/konni-targets-developers-with-ai-malware/) — North Korean operators used Discord lures and LNK files to launch an AI-assisted PowerShell backdoor with persistence, UAC bypass and C2 beaconing. (not read: fetch limit)
- [Reborn in Rust: MuddyWater evolves tooling with RustyWater implant](https://www.cloudsek.com/blog/reborn-in-rust-muddywater-evolves-tooling-with-rustywater-implant) — A Middle East-focused spear-phishing campaign dropped a Rust implant via Word documents, with anti-debugging, encrypted C2 and registry persistence. (not read: fetch limit)
- [VoidLink: the cloud-native malware framework](https://research.checkpoint.com/2026/voidlink-the-cloud-native-malware-framework/) — A modular Linux framework in Zig, Go and C with reconnaissance, credential harvesting, rootkits and Kubernetes/Docker-aware exploitation. (not read: fetch limit)
- [Fake ad blocker extension crashes the browser for ClickFix attacks](https://www.bleepingcomputer.com/news/security/fake-ad-blocker-extension-crashes-the-browser-for-clickfix-attacks/) — A malvertised "NexShield" extension ran PowerShell downloaders that installed ModeloRAT and led to enterprise network compromise. (not read: fetch limit)

### Into the blogosphere
- [Resilient Cyber Newsletter #62](https://resilientcyber.beehiiv.com/p/resilient-cyber-newsletter-62) — Chris Hughes's weekly issue on Netskope's IPO filing, AI-driven attacks and tooling, and Black Hat takeaways including identity-threat detection. (not read: fetch limit)
- Two more newsletters had no clean address in the email: Darwin Salazar's TCP #116 (Starlink and Iran, AI scanning of infrastructure, cybercrime data leaks, CrowdStrike acquisitions) and Cyber Markets Brief #42 (Google Unified Security, Forrester and Gartner on exposure management).

### This week's academia
- [Red Teaming with Artificial Intelligence-Driven Cyberattacks: A Scoping Review](https://arxiv.org/abs/2503.19626) — Screens 470 records and catalogues AI-enabled attack vectors (automated penetration, exfiltration, credential harvesting, social engineering), noting that AI speeds reconnaissance and lowers the skill needed. (not read: fetch limit)
- [Securing the AI Frontier: Urgent Ethical and Regulatory Imperatives for AI-Driven Cybersecurity](https://arxiv.org/abs/2501.10467) — Surveys regulatory frameworks such as the EU's risk-based model and the ethical risks of AI in defence (bias, privacy, transparency, accountability), arguing for harmonised policy. (not read: fetch limit)
- [Adversarial Defense in Cybersecurity: A Systematic Review of GANs for Threat Detection and Mitigation](https://arxiv.org/abs/2509.20411) — Synthesises 185 studies into a taxonomy; GANs help intrusion detection, malware classification and IoT security, but training instability, benchmarking gaps, cost and explainability block deployment. (not read: fetch limit)
- [Zero Trust Cybersecurity: Procedures and Considerations in Context](https://arxiv.org/abs/2505.18872) — Evaluates zero-trust architecture (continuous authentication, least privilege, assume breach) with cases from libraries and education settings. (not read: fetch limit)
- [Advancing Cybersecurity Through Machine Learning: A Scientometric Analysis](https://researchportal.northumbria.ac.uk/en/publications/advancing-cybersecurity-through-machine-learning-a-scientometric-/) — Maps research output on ML for security (growth, leading institutions, intrusion detection and malware analytics) and notes influence is concentrated in a few hubs. (not read: fetch limit)
- [Integrating Artificial Intelligence into the Cybersecurity Curriculum in Higher Education](https://www.mdpi.com/2227-7102/15/11/1540) — A literature review of how universities teach AI in security courses, recommending more hands-on work on automated defence, adversarial ML and AI risk governance. (not read: fetch limit)

## Packages and tools

- [VMware ESXi](https://www.vmware.com/products/cloud-infrastructure/esxi-and-esx) — Hypervisor with a sandbox-escape flaw now used by ransomware gangs. · area: devops-infra
- [Hugging Face Hub](https://huggingface.co/) — Model and file hosting platform abused to host Android malware variants. · area: ai-llm

## Worth learning next

- Runtime threat detection for containers and Kubernetes nodes (for example eBPF-based tools) to catch frameworks like VoidLink that image scanning misses.
- How to verify artifacts pulled from public registries (npm, Hugging Face, Docker Hub) with checksums, signatures and allow-lists.

## Source

- Issue on the web: https://secpro.substack.com/p/232-peering-at-the-rogues-gallery
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19c33e99e844e5a7)
