---
title: "#250: Security Became Autonomous"
source: "SecPro"
date: 2026-06-26
topic: security
tags: [security-operations, ai-security, incident-response, vulnerability-management, agent-governance, automation-bias]
link: "https://secpro.substack.com/p/security-became-autonomous"
gmail_thread: "19f04b17b7e9b6a2"
---

## Summary

Part two of SecPro's "How cybersecurity changed in 2026" series looks at the security operations centre moving from automation to autonomy. Classic SOAR playbooks handled predictable cases (quarantine an email, block a hash) but broke down on multi-step attacks spread across identities, cloud services and legitimate admin tools; AI systems now gather evidence across platforms, build investigation timelines and, within set limits, act without waiting for a person. The essay argues analysts move from collecting evidence to validating machine reasoning, and that trust, explainability, graduated authority and audit logs become security controls in their own right. It also covers the new risks: prompt injection and data poisoning against the defensive AI, and automation bias in analysts. The web version is paywalled; the note is from the full email, which only has tracking links, so reading-list URLs were found by title.

## Key takeaways

- Grant autonomy by risk tier, not all at once: let AI isolate a ransomware-behaving endpoint or fix exposed storage on its own, but keep disconnecting critical systems, revoking privileged access or stopping production behind explicit human approval, and widen the scope only as confidence grows.
- Every autonomous action needs an explanation, the evidence behind it, a stated confidence and an audit log entry, so it can be reconstructed and challenged later; without that, teams will never trust it enough to use it.
- Prioritise vulnerabilities by exploitability in your own environment (asset criticality, reachable attack paths, compensating controls, seen adversary behaviour) rather than by raw CVSS score.
- The defensive AI is itself an attack surface: an attacker who can plant text or data the investigator reads can steer its conclusions, so treat its inputs like untrusted input.
- Automation bias is the quiet failure mode: analysts who accept AI conclusions by default miss subtle errors and novel techniques, so design the workflow to make people review, not rubber-stamp.

## Links

- [#249: Vibe Coding Changed the Security Perimeter](https://secpro.substack.com/p/249-vibe-coding-changed-the-security) — Part one of the series, on how AI-generated software changed what security teams have to defend; filed as [its own note](2026-06-19-secpro-249-vibe-coding-changed-security-perimeter.md). (not read: fetch limit)

### Further reading

- Mandiant AI and security operations research, Google Cloud — Google Cloud's research on applying AI to SOC work. (not read: link not resolved)
- [Microsoft Security Copilot documentation](https://learn.microsoft.com/en-us/copilot/security/) — Microsoft's docs for its generative AI assistant for security teams, covering incident summaries, guided response and agents. (not read: fetch limit)
- [NIST AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework) — NIST's voluntary framework for managing AI risk through the Govern, Map, Measure and Manage functions. (not read: fetch limit)
- [NIST AI RMF Playbook](https://airc.nist.gov/airmf-resources/playbook) — Suggested, voluntary actions for each outcome in the AI RMF core, meant to be picked from rather than followed as a checklist, downloadable as PDF, CSV, Excel or JSON.
- [MITRE ATT&CK Evaluations](https://www.mitre.org/news-insights/impact-story/mitre-attck-evaluations-indispensable-resource-global-cyber-defenders) — MITRE's open evaluations that run emulated adversary campaigns against security products and publish how each detects them. (not read: fetch limit)
- "GenAI-Driven Threat Detection with Microsoft Security Copilot" — A piece on using Security Copilot for generative-AI threat detection. (not read: link not resolved)
- [STRIDE-AI: A Threat Modeling Framework for Generative AI Security Assessment](https://arxiv.org/abs/2605.17163) — Adapts STRIDE to probabilistic AI systems (data poisoning and jailbreaks in place of classic tampering and privilege flaws) inside a six-phase process: map data flows, list threats at each trust boundary, build AI-specific attack trees, score likelihood times impact; in a sandboxed Llama-3-8B chatbot study it flagged indirect prompt injection as critical and mitigations cut attack success from 80% to 15%.

## Packages and tools

- [Microsoft Security Copilot](https://learn.microsoft.com/en-us/copilot/security/) — Generative AI assistant and agents for SOC investigation and response. · area: security
- [MITRE ATT&CK](https://attack.mitre.org/) — Knowledge base of adversary tactics and techniques used to map detections. · area: security

## Worth learning next

- Threat modelling an LLM feature in a Node.js backend with STRIDE-AI: trust boundaries, indirect prompt injection and data poisoning.
- Designing approval tiers and audit logging for any agent that can take actions in production (AWS IAM scopes, human-in-the-loop gates).

## Source

- Issue on the web: https://secpro.substack.com/p/security-became-autonomous
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19f04b17b7e9b6a2)
