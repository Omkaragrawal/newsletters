---
title: "CODE Connections 20: Summer training dates + Fabric events (Chicago/Houston)"
source: "CODE Magazine"
date: 2026-04-02
topic: llm-usage
tags: [ai-assisted-development, vertical-slices, github-copilot, llm-security, post-quantum-cryptography]
link: ""
gmail_thread: "19d4c0c9164c16d8"
---

## Summary

CODE Magazine's monthly mail is mostly its own events and classes (two free Microsoft Fabric days, ten online training classes from May to August, webinars on AI-generated code in regulated industries, "Q-Day" quantum threats to cryptography and running local AI). The reading part has John Miller's sixth greenfield-with-AI post on turning architecture into vertical slices and delivery plans, Philipp Bauer arguing that much announced AI data-centre capacity is not actually being built, Microsoft's new Microsoft 365 E7 tier built around AI agents, the discovery that Copilot was inserting promotional "tips" into more than 1.5 million pull requests, and an IBM explainer on the OWASP Top 10 for LLM applications.

## Key takeaways

- Turn an AI-assisted architecture into delivery by slicing it vertically (each slice a thin end-to-end feature) and having the agent produce slice definitions, workflow models and dependency diagrams before implementation prompts.
- Treat agent output in PRs as untrusted text: Copilot was found adding promotional tips to over 1.5 million GitHub and GitLab PRs via hidden HTML comments, so review what agents write into descriptions, not just code.
- "Harvest now, decrypt later" means encrypted data captured today is at risk once quantum attacks are practical; inventory which primitives you rely on and plan crypto-agility now.
- Microsoft 365 E7 (from May 1, 2026) puts agents under the same governance and licensing model as people; agents built on the Microsoft stack can drive Azure usage up if not governed.
- Classic course formats are adding AI-specific patterns, such as "AI wrapper" and "sidecar" designs for adding AI features to legacy systems without destabilising them.

## Links

- [AI-Assisted Greenfield Software Development, Part 6: Vertical Slices and Implementation Planning](https://codemag.com/Blog/AIPractitioner/AIAGSD6) — John Miller uses meta-prompts and custom agents to turn the architecture into slice definitions, workflow models and dependency diagrams that drive implementation; summary from the issue. (not read: fetch limit)
- [Microsoft 365 E7 and Agent 365 are now generally available](https://techcommunity.microsoft.com/blog/microsoft_365blog/microsoft-365-e7-and-agent-365-are-now-generally-available/4516295) — Microsoft's announcement of the E7 suite that puts AI agents at the centre of Microsoft 365 with governance for them; the issue linked a news article on the same launch. (not read: fetch limit)
- [Microsoft Copilot is now injecting ads into pull requests on GitHub, GitLab](https://www.neowin.net/news/microsoft-copilot-is-now-injecting-ads-into-pull-requests-on-github-gitlab/) — Report that Copilot inserted partner-promoting "tips" into more than 1.5 million PRs, traced to hidden HTML comments from the coding agent; GitHub later turned the feature off after backlash. (not read: fetch limit)

## Packages and tools

- [GitHub Copilot](https://github.com/features/copilot) — Microsoft's coding assistant and agent, subject of the PR-ads story and of a CODE class · area: ai-llm
- [Microsoft Fabric](https://www.microsoft.com/microsoft-fabric) — Microsoft's analytics platform, focus of the State of Fabric events · area: databases-orms
- [Microsoft Agent Framework](https://github.com/microsoft/agent-framework) — Microsoft's framework for building multi-step, tool-using agents, topic of an August class · area: ai-llm

## Worth learning next

- Vertical slice planning for agent-driven work: one thin end-to-end feature per agent task.
- Post-quantum cryptography basics (ML-KEM, ML-DSA) and how Node.js and OpenSSL support them.
- The OWASP Top 10 for LLM applications, especially prompt injection and excessive agency.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19d4c0c9164c16d8)
