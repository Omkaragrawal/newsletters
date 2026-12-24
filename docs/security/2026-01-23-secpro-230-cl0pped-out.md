---
title: "#230: Cl0pped Out"
source: "SecPro"
date: 2026-01-23
topic: security
tags: [ransomware, security-news, threat-landscape, phishing, ai-security, research-papers]
link: "https://secpro.substack.com/p/230-cl0pped-out"
gmail_thread: "19bebe9e9362a6be"
---

## Summary

SecPro's weekly issue built around its Cl0p indicators-of-compromise feature (filed separately), plus news bytes, a blogosphere round-up and a set of academic reviews on AI in security. The news covers a SmarterMail authentication bypass exploited two days after its patch, EU plans to exclude high-risk suppliers from critical networks, staffing losses at CISA, a LastPass-themed phishing wave, North Korea's KONNI group using AI-generated PowerShell backdoors against blockchain developers, automated FortiGate takeovers through SSO, new Andariel RATs, a Cloudflare WAF bypass via the ACME challenge path, a CVSS 9.8 command injection in Apache bRPC and the two-million-device Kimwolf IoT botnet. The academic section is mostly literature reviews of LLMs and GANs for defence. A sponsor slot (a DSPM/DLP webinar) is left out. Links in the email are tracking redirects; the clean URLs below were found by title, and the web fetch budget had run out, so bullets are from the issue's text.

## Key takeaways

- The patch-to-exploit window is now about two days: the SmarterMail auth bypass was used in the wild almost immediately after the fix shipped, because attackers diff and decompile patches; internet-facing servers need patching measured in hours, not weeks.
- "Patched" isn't always fixed: automated campaigns created rogue admin accounts on FortiGate firewalls through FortiCloud SSO and pulled their configs, including on devices that had the December patch; watch for new admin accounts and config exports, not just version numbers.
- Edge services can be bypassed through special paths: the Cloudflare issue let requests to the ACME HTTP-01 challenge path reach origin servers without WAF rules, a reminder to lock origins to the CDN's IPs or authenticated origin pulls instead of trusting the WAF alone.
- Debug and profiling endpoints are attack surface: Apache bRPC's heap-profiler endpoint allowed unauthenticated remote command execution (CVE-2025-60021, CVSS 9.8); never expose built-in diagnostics ports publicly.
- Attackers are using LLMs to write malware: KONNI's PowerShell backdoor carries signs of AI generation and targets developers with project-themed lures, so developer machines and their credentials are prime targets.

## Links

### This week's article

- [Cl0p's IoCs](../security/2026-01-23-secpro-cl0p-iocs.md) — The issue's feature on Cl0p's indicators of compromise; see the separate note.
- The adversary moves in the age of AI (SecPro social-engineering series) — Entry point to the newsletter's series on social engineering, with five follow-on articles. (not read: link not resolved)

### News Bytes

- [SmarterMail auth bypass exploited in the wild](https://thehackernews.com/2026/01/smartermail-auth-bypass-exploited-in.html) — A newly patched authentication bypass in SmarterTools SmarterMail was being exploited two days after the fix was released. (not read: fetch limit)
- EU unveils cybersecurity overhaul to restrict high-risk suppliers — The European Commission proposed revising the Cybersecurity Act to tighten supply-chain security, simplify certification, strengthen ENISA and mandate excluding designated high-risk vendors from critical networks. (not read: no link in issue)
- Lawmakers press CISA on workforce reductions — US lawmakers questioned the acting CISA director over losing nearly a third of the agency's staff. (not read: link not resolved)
- [LastPass warns of fake maintenance emails](https://blog.lastpass.com/posts/new-phishing-campaign-targeting-lastpass-customers) — LastPass alert about phishing mails asking users to "create a backup" of their vault, designed to steal master passwords. (not read: fetch limit)
- [KONNI targets developers with AI-generated malware](https://research.checkpoint.com/2026/konni-targets-developers-with-ai-malware/) — Check Point research on the North Korea-linked group deploying an AI-generated PowerShell backdoor against blockchain developers using tailored lures. (not read: fetch limit)
- [Automated FortiGate attacks exploit FortiCloud SSO](https://thehackernews.com/2026/01/automated-fortigate-attacks-exploit.html) — Mass campaigns create unauthorised admin accounts on FortiGate devices through SSO, export configurations and keep persistent access. (not read: fetch limit)
- Andariel unveils new RATs with advanced evasion (WithSecure, PDF) — Three previously undocumented remote-access trojans, JelusRAT, StarshellRAT and GopherRAT, used by DPRK-linked Andariel with evasive C2. (not read: link not resolved)
- [Cloudflare ACME path vulnerability](https://blog.cloudflare.com/acme-path-vulnerability/) — Cloudflare's write-up of a bug where ACME challenge requests could bypass WAF protections to reach origins; the issue pairs it with a Windows Admin Center Azure SSO flaw allowing tenant-wide compromise, both patched. (not read: fetch limit)
- [CVE-2025-60021: command injection in Apache bRPC heap profiler](https://www.cyberark.com/resources/threat-research/cve-2025-60021-cvss-9-8-command-injection-in-apache-brpc-heap-profiler) — Critical unauthenticated remote command execution affecting thousands of exposed bRPC instances. (not read: fetch limit)
- Zero-day exploits surge, phishing and IoT botnet threats — Government feeds note more zero-days exploited before disclosure and the Kimwolf botnet infecting over two million IoT devices for DDoS and proxy services. (not read: link not resolved)

### Into the blogosphere

- Cybersecurity round-up 2025 (Nandagopal S.) — Reviews 2025's largest incidents, including a 16-billion-credential leak, a big SaaS supply-chain breach and the largest US healthcare ransomware attack, drawing lessons on identity, third-party risk and resilience. (not read: link not resolved)
- Cybersecurity predictions (Frank Wang) — Forecasts AI reshaping SOC work and driving vendor consolidation, plus IPO and M&A effects on the industry. (not read: link not resolved)
- AI: The Next Level, The Show Must Not Go On, Failure to Comply (Jonathan Care, CISO Intelligence) — On ransomware shifting from encryption to data exfiltration, with guidance for CISOs. (not read: link not resolved)
- Security Check-in Quick Hits: Gogs zero-day exploits and record ransomware (Rod Trent) — Short update on exploitation of Gogs zero-days and a ransomware surge driven by unpatched systems. (not read: link not resolved)
- Security Check-in Quick Hits: Ransomware rampage, data deluge and more (Rod Trent) — Another round-up covering critical-infrastructure ransomware, large breaches and malware trends. (not read: link not resolved)

### This week's academia

- Securing the AI Frontier: Ethical and Regulatory Imperatives for AI-Driven Cybersecurity (Kulothungan) — Traces AI regulation including the EU AI Act and covers bias, transparency, accountability and human oversight in AI defence systems, arguing for a unified global approach. (not read: link not resolved)
- Adversarial Defense in Cybersecurity: A Systematic Review of GANs for Threat Detection and Mitigation — Taxonomy of 2021-2025 GAN research for intrusion detection, malware analysis and IoT security, noting stable training (WGAN-GP) and gaps in benchmarks and explainability. (not read: link not resolved)
- Organizational Adaptation to Generative AI in Cybersecurity: A Systematic Review (Nott) — From 25 studies, finds three adaptation patterns: LLMs for security tasks, GenAI-assisted risk detection and AI-driven threat hunting, with governance and human oversight as success factors. (not read: link not resolved)
- [From Texts to Shields: Convergence of Large Language Models and Cybersecurity](https://arxiv.org/abs/2505.00841) — Survey of LLMs in network security, vulnerability analysis (including 5G) and security analytics, plus trust, interpretability and ethics. (not read: fetch limit)
- [When LLMs Meet Cybersecurity: A Systematic Literature Review](https://arxiv.org/abs/2405.03644) — Review of 300+ works on how security LLMs are built, which defence tasks they serve and open challenges. (not read: fetch limit)
- Cybersecurity in Higher Education Institutions: A Systematic Review — Attack trends, vulnerabilities specific to open academic networks, and technical and organisational defences. (not read: link not resolved)

## Packages and tools

- [Apache bRPC](https://github.com/apache/brpc) — C++ RPC framework; CVE-2025-60021 is a command injection in its heap profiler endpoint. · area: http-networking
- [SmarterMail](https://www.smartertools.com/smartermail/business-email-server) — Self-hosted mail server with an actively exploited auth bypass. · area: security
- [LastPass](https://www.lastpass.com/) — Password manager whose users are targeted by fake backup emails. · area: security

## Worth learning next

- Origin lockdown behind a CDN or WAF: allow-listing CDN IPs, mTLS or authenticated origin pulls, and why WAF rules alone can be bypassed.
- Keeping diagnostics (pprof, heap profilers, Node.js `--inspect`) off public interfaces in production.
- A patch SLA for internet-facing services, given exploit windows of a couple of days.

## Source

- Issue on the web: https://secpro.substack.com/p/230-cl0pped-out
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19bebe9e9362a6be)
