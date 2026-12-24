---
title: "#249: Building an AI-Ready SOC, part II"
source: "SecPro"
date: 2026-08-28
topic: security
tags: [security-operations, ai-security, agent-permissions, rag, governance, least-privilege]
link: "https://secpro.substack.com/p/249-building-an-ai-ready-soc-part"
gmail_thread: "1a0493718cbe7455"
---

## Summary

The second part of SecPro's series on bringing AI into a Security Operations Centre moves from data foundations to architecture. It splits an AI-ready SOC into layers (data, knowledge, intelligence, agents, action and governance), explains what each does and how weaknesses in one limit the ones above, and follows a compromised-account investigation through the stack. The theme is that an AI SOC is an ecosystem wired into existing tools through a controlled orchestration layer, with humans keeping the consequential decisions; part III will cover the AI itself as attack surface.

## Key takeaways

- AI does not remove the need for normalised, structured telemetry: consistent schemas, timestamps and entity identifiers are what let an agent correlate events across SIEM, EDR, identity and cloud logs, and an agent can't compensate for poor entity resolution the way an analyst can.
- Treat AI agents as identities: narrowly scoped credentials, least privilege, logged actions. Read-only EDR access is a different risk from being able to isolate endpoints or disable accounts.
- Put an orchestration layer between agents and enterprise APIs: agents request actions through a controlled interface that applies policy and approvals and records everything centrally, rather than calling APIs directly because they are reachable.
- Tier autonomy by risk: enrichment, telemetry collection and ticket creation can be automated; containment of production systems or privileged accounts needs analyst or higher approval.
- Route tasks to different models (a small model for routine alert classification, a stronger one for complex investigations) and evaluate each capability for the task it is used for.
- RAG supplies the organisation's notion of "normal" (internal scripts, asset owners, past incidents) without retraining, but the knowledge base becomes a target, so apply access control, source validation and change monitoring to it.
- Measure against a pre-AI baseline (mean investigation time, alert capacity, false-positive rate, response time); fast but unreliable investigations that need heavy correction are not an improvement.

## Links

The email carries Substack tracking redirects; clean URLs were found by search or reused from earlier notes in this series. The fetch budget was used up, so summaries come from the issue text. A promoted MCP security summit is left out.

- [#248: Building an AI-Ready SOC, part 1](https://secpro.substack.com/p/248-building-an-ai-ready-soc-part) — The first article: telemetry, structured data, identity information and workflows as prerequisites for AI in the SOC. (not read: fetch limit)
- [MITRE ATT&CK](https://attack.mitre.org) — The adversary technique knowledge base the knowledge layer maps observed behaviour to. (not read: fetch limit)
- [Google Secure AI Framework (SAIF)](https://developers.google.com/machine-learning/resources/saif) — Google's framework separating AI security into data, infrastructure, model and application layers, with a view for agentic AI. (not read: fetch limit)
- [SAIF and Google Cloud](https://cloud.google.com/use-cases/secure-ai-framework) — Practical companion covering model and data inventories, access controls, input and output validation, agent permissions and observability, red teaming and threat detection. (not read: fetch limit)
- [NIST AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework) — NIST's voluntary framework for managing AI risk across design, development, deployment and use. (not read: fetch limit)
- [NIST AI 600-1: Generative AI Profile](https://www.nist.gov/publications/artificial-intelligence-risk-management-framework-generative-artificial-intelligence) — Companion to the AI RMF with extra considerations for generative AI. (not read: fetch limit)
- [MITRE ATLAS](https://atlas.mitre.org) — ATT&CK-style knowledge base of adversary tactics and techniques against AI systems, including generative and agentic AI. (not read: fetch limit)
- [OWASP GenAI LLM Top 10 2026](https://genai.owasp.org/home/resources/owasp-genai-llm-top-10-2026/) — Application-layer risks once an LLM is connected to enterprise data and tools, now in its 2026 edition. (not read: fetch limit)
- SIEM and data-source overview — Background on the telemetry sources that make up the data layer. (not read: link not resolved)
- Model selection for security workloads — Background on matching model size and cost to SOC tasks. (not read: link not resolved)

## Packages and tools

- [MITRE ATLAS](https://atlas.mitre.org) — Adversarial AI threat knowledge base. · area: security
- [MITRE ATT&CK](https://attack.mitre.org) — Adversary tactics and techniques framework. · area: security
- [OWASP GenAI Security Project](https://genai.owasp.org) — LLM and agent security guidance, including the LLM Top 10. · area: security

## Worth learning next

- Designing an agent tool gateway: per-tool permissions, approval tiers and an audit log, applicable to any backend that lets LLM agents act.
- RAG poisoning and provenance controls for internal knowledge bases.
- Log normalisation schemas (OCSF, ECS) and entity resolution across log sources.

## Source

- Issue on the web: https://secpro.substack.com/p/249-building-an-ai-ready-soc-part
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0493718cbe7455)
