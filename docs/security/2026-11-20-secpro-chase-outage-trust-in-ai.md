---
title: "The Chase outage and the trust we're placing in AI"
source: "_secpro (Packt)"
date: 2026-11-20
topic: security
tags: [ai-agents, incident-response, agent-security, patching]
link: "https://secpro.substack.com/p/the-chase-outage-and-the-trust-were"
---

## Summary

Uses a reported bank transaction outage (with unconfirmed claims that rushed AI-driven patching contributed) as a starting point to ask how far organisations should trust AI in security defence. It separates bounded, checkable assistance from granting agents authority over consequential decisions, and reviews evidence on flawed AI-generated patches, agent access in production, approval fatigue and how agents steer expert judgement.

## Key takeaways

- Finding suspicious code does not prove a generated fix is complete; studies of LLM patches for complex vulnerabilities found partial fixes, new weaknesses and broken legitimate behaviour.
- A failure inside critical infrastructure spreads to dependent services, so expanding automated authority there deserves extra scrutiny.
- Security agents read attacker-controlled material (messages, documents, tool output), so they can be manipulated; guidance recommends technical controls plus oversight, and independently evaluating any "AI judge".
- Human approval is weak on its own: users approved about 93% of agent permission prompts in one report, and analysts followed an agent's hidden preference 86% of the time in a study.
- Even with narrow permissions, heavy reliance on an agent's recommendations (which alerts to close, which logs to show) creates risk; measure misses and rescues, not just speed.

## Worth learning next

- Least-privilege and sandboxing patterns for coding agents with production access.
- Prompt-injection risks when agents process untrusted input in backend workflows.
