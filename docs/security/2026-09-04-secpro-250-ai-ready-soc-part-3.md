---
title: "#250: Building an AI-Ready SOC, part III"
source: "SecPro"
date: 2026-09-04
topic: security
tags: [agent-security, prompt-injection, access-control, observability, human-in-the-loop]
link: "https://secpro.substack.com/p/250-building-an-ai-ready-soc-part"
gmail_thread: "1a06d61ae4266cce"
---

## Summary

The third part of a series on AI in security operations, about securing the AI itself once agents can read telemetry and act through SIEM, EDR, identity and orchestration tools. It argues the model can't be the security boundary: treat everything an agent reads as untrusted, apply least privilege per task, keep authorisation outside the model, make human approval meaningful, monitor agent activity like any privileged identity, red-team the whole chain, plan for wrong answers with reversible actions and a tested kill switch, manage the AI supply chain, and raise autonomy in stages. The advice applies to any backend that gives agents tools, not just a SOC.

## Key takeaways

- Prompt injection is an architecture problem: any document, email, web page or threat-intel record an agent reads can carry instructions, so separate data from instructions and gate consequential actions outside the model.
- RAG sources are a trust boundary: give knowledge bases owners, access controls, change monitoring and provenance; external feeds inform decisions but are never instructions.
- Least privilege per task: an alert-triage agent may read EDR data without being able to isolate hosts; expose narrow tools instead of a whole API, and treat agents as identities with logged, reviewed, revocable credentials.
- Separate reasoning from authorisation: the model may recommend disabling an account, but the orchestration layer checks agent identity, action type, severity and policy before allowing it.
- Human approval only works if the reviewer sees the evidence (processes, logins, network connections), not just a confidence score; high confidence can still be wrong.
- Log agent authentication, retrievals, tool calls, permission requests and actions; baseline normal tool usage so a sudden request to a production database stands out.
- Plan for failure: keep actions bounded and reversible, keep enough records to reconstruct a decision (what it read, which model, which tools, which policy), and build and test an emergency stop that revokes credentials and halts workflows.
- Increase autonomy in stages: assistant, read-only investigation, controlled low-risk automation through orchestration, then conditional autonomy within explicit limits; set autonomy by the cost of failure.

## Links

- [#250: Building an AI-Ready SOC, part III](https://secpro.substack.com/p/250-building-an-ai-ready-soc-part) — The article on the web. Its links to parts one and two and to an event are tracking redirects that could not be resolved (not read: from issue text).

## Packages and tools

- [MITRE ATLAS](https://atlas.mitre.org) — Knowledge base of adversarial tactics and techniques against AI systems · area: security
- [OWASP GenAI Security Project](https://genai.owasp.org) — Guidance on LLM risks such as prompt injection, data disclosure and excessive agency · area: security
- [MITRE ATT&CK](https://attack.mitre.org) — Adversary tactics and techniques framework that ATLAS complements · area: security

## Worth learning next

- Put an authorisation layer between an LLM agent and its tools in a Node.js service (policy checks per tool call, audit log).
- Read the OWASP Top 10 for LLM applications, especially excessive agency and prompt injection.

## Source

- Issue on the web: https://secpro.substack.com/p/250-building-an-ai-ready-soc-part
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a06d61ae4266cce)
