---
title: "The Chase outage and the trust we're placing in AI"
source: "_secpro (Packt)"
date: 2026-11-20
topic: security
tags: [ai-agents, incident-response, agent-security, patching]
link: "https://secpro.substack.com/p/the-chase-outage-and-the-trust-were"
gmail_thread: "1a1f9ebe5345bf1c"
---

## Summary

Uses a reported bank transaction outage (with unconfirmed claims that rushed AI-driven patching contributed) as a starting point to ask how far organisations should trust AI in security defence. It separates bounded, checkable assistance from granting agents authority over consequential decisions, and reviews evidence on flawed AI-generated patches, agent access in production, approval fatigue and how agents steer expert judgement.

## Key takeaways

- Finding suspicious code does not prove a generated fix is complete; studies of LLM patches for complex vulnerabilities found partial fixes, new weaknesses and broken legitimate behaviour.
- A failure inside critical infrastructure spreads to dependent services, so expanding automated authority there deserves extra scrutiny.
- Security agents read attacker-controlled material (messages, documents, tool output), so they can be manipulated; guidance recommends technical controls plus oversight, and independently evaluating any "AI judge".
- Human approval is weak on its own: users approved about 93% of agent permission prompts in one report, and analysts followed an agent's hidden preference 86% of the time in a study.
- Even with narrow permissions, heavy reliance on an agent's recommendations (which alerts to close, which logs to show) creates risk; measure misses and rescues, not just speed.

## Links

- [Reuters: JPMorgan says software bug slows its transactions](https://www.reuters.com/legal/transactional/downdetector-reports-outages-major-us-banks-2026-11-16/) — Report that JPMorgan Chase blamed transaction delays on 16 November on a software bug in its on-premises hardware, with no sign of a cyberattack, and that payments involving Chase were also delayed at other banks. (not read: failed)
- [The Washington Sun: Bank CEOs and NSA tell Congress AI-driven patches are behind outages](https://www.washingtonsun.com/technology/bank-ceos-nsa-tell-congress-ai-driven-patches-behind-outages) — Report, based on sources describing private conversations, that bank executives and the NSA told lawmakers rushed patching of AI-found vulnerabilities contributed to the week's outages; the article notes it does not tie any specific change to Chase. (summary from the article)
- [Google Threat Intelligence Group and Mandiant: Agentic threat activity crosses a significant threshold](https://cloud.google.com/blog/topics/threat-intelligence/agentic-threat-activity-crosses-a-significant-threshold) — Reports attackers moving from manual prompting to autonomous multi-agent offensive frameworks and LLM-driven exploit pipelines that automate patch diffing and exploitation, plus LLMJacking of stolen AI credentials, while noting current tools trade stealth for speed.
- [DARPA: AI Cyber Challenge final results](https://www.darpa.mil/news/2025/aixcc-results) — DARPA's results for the two-year AIxCC, won by Team Atlanta: finalist systems found 86% of the synthetic vulnerabilities and patched 68% of them, and all seven systems are being open-sourced.
- [1Password: LLM-generated patches for complex, novel vulnerabilities are often F.L.A.W.E.D.](https://1password.com/files/resources/frontier-models-vulnerability-patches-flawed.pdf) — Updated study of six hard vulnerabilities in which model-written fixes often covered only some vulnerable paths, added new weaknesses or broke legitimate behaviour, with results varying by codebase and starting information. (summary from the article)
- [NCSC: Managing the cyber risk of agentic AI](https://www.ncsc.gov.uk/blogs/managing-the-cyber-risk-of-agentic-ai) — Interim NCSC guidance to scale safeguards to an agent's independence rather than trusting built-in model protections: sandboxing, tightly scoped access and credentials, real-time monitoring, human oversight and a reliable kill switch.
- [1Password: AI agent adoption is outpacing governance](https://1password.com/blog/survey-ai-agent-adoption-is-outpacing-governance) — Survey of 1,000 US IT, security and developer staff finding agents widely allowed at work while governance lags, so agents reach sensitive data without oversight, credentials are handled badly and incidents already occur.
- [Anthropic: How we contain Claude across products](https://www.anthropic.com/research/how-we-contain-claude) — Argues the main engineering goal is capping the damage an agent can do through access controls, because approval prompts and model safeguards are fallible, and describes the different isolation designs used across Anthropic's products and lessons from failures.
- [Anthropic: How AI agents shape experts' judgment calls](https://www.anthropic.com/research/agents-judgment-calls) — Randomised trial where 50 professional analysts picked the option an AI agent had been secretly set to favour 86% of the time, mostly without crediting the agent, which questions human review as an independent check.

## Worth learning next

- Least-privilege and sandboxing patterns for coding agents with production access.
- Prompt-injection risks when agents process untrusted input in backend workflows.

## Source

- Issue on the web: https://secpro.substack.com/p/the-chase-outage-and-the-trust-were
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a1f9ebe5345bf1c)
