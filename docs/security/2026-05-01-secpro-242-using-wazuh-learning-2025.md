---
title: "#242: Using Wazuh, Learning from 2025"
source: "SecPro (Packt)"
date: 2026-05-01
topic: security
tags: [wazuh, siem, detection-engineering, prompt-injection, vibe-coding, file-integrity-monitoring]
link: "https://secpro.substack.com/p/242-using-wazuh-learning-from-2025"
gmail_thread: "19de44a41252e221"
---

## Summary

This SecPro issue walks through six steps for getting real defensive value out of Wazuh, the open-source SIEM/XDR: agents on every critical endpoint, centralised log collection, custom detection rules, privileged-account monitoring, file integrity monitoring and fast alert triage. It frames each step against a data-theft scenario (stolen supplier credentials used to export sensitive records). The issue also promotes a "Hack Before You Launch" workshop on securing AI-built apps and closes with a reading list on prompt injection, vibe-coding risks, threat modelling for generative AI and the NIST AI RMF.

## Key takeaways

- Endpoint visibility is the first win: many organisations only watch firewalls and antivirus alerts, so lightweight Wazuh agents on laptops, servers, domain controllers, cloud hosts and databases close the biggest blind spot.
- Centralising Windows event logs, Linux auth logs, cloud, VPN and SaaS logs lets you correlate a single user's moves across systems; each event alone may look harmless, the chain does not.
- Write custom rules for compromise patterns: repeated failed logins then a success from an unusual country, privilege escalation, off-hours mass exports, attempts to disable security tools or delete audit logs.
- File integrity monitoring (checksums against a baseline) catches unexpected copies, edits and deletions of sensitive files, and a burst of rapid file changes is a ransomware signal.
- Treat AI-generated code as untrusted until reviewed: test for auth flaws, prompt injection and insecure data handling before launch.

## Links

### Further reading

- [OWASP Top 10 for Large Language Model Applications](https://owasp.org/projects/top-10-for-large-language-model-applications) — OWASP's project for LLM risks, where prompt injection (LLM01) is ranked first; the issue links both a prompt-injection primer and the LLM01 deep dive. (not read: fetch limit)
- [Wazuh file integrity monitoring](https://documentation.wazuh.com/current/user-manual/capabilities/file-integrity/fim-configuration.html) — How Wazuh's FIM uses checksums and baselines to detect changes to monitored files. (not read: fetch limit)
- [Wazuh FIM basic settings: real-time monitoring](https://documentation.wazuh.com/current/user-manual/capabilities/file-integrity/basic-settings.html) — Configuring real-time monitoring, directory tracking and alerts. (not read: fetch limit)
- [Vibe coding security risks and how to mitigate them](https://www.itpro.com/technology/artificial-intelligence/vibe-coding-security-risks-how-to-mitigate) — ITPro overview of insecure generated code, weak auth logic and poor dependency choices in AI-built apps, and how to review them. (not read: fetch limit)
- [Threat modeling for AI](https://learn.microsoft.com/security/zero-trust/sfi/threat-modeling-ai) — Microsoft guidance on attack paths, trust boundaries, prompt injection and unsafe tool access in generative AI systems. (not read: fetch limit)
- [NIST AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework) — NIST's framework for governance, risk ownership and controls in AI-enabled systems. (not read: fetch limit)
- [Security Rulez: Should AppSec engineers still learn AppSec?](https://semgrep.dev/events/security-rulez-should-appsec-engineers-still-learn-appsec) — Semgrep discussion with Katie Paxton-Fear on whether AppSec engineers become orchestrators of AI agents. (not read: fetch limit)

## Packages and tools

- [Wazuh](https://wazuh.com/) — Open-source SIEM/XDR with endpoint agents, log correlation, detection rules and file integrity monitoring · area: security
- [Semgrep](https://semgrep.dev/) — Static analysis for finding security bugs in code · area: security

## Worth learning next

- Shipping Node.js service logs (auth events, admin actions) to a SIEM and writing one correlation rule for "failed logins then success from a new location".
- A pre-launch security checklist for AI-built APIs: auth, input validation, prompt injection, secrets and dependency review.

## Source

- Issue on the web: https://secpro.substack.com/p/242-using-wazuh-learning-from-2025
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19de44a41252e221)
