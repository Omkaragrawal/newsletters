---
title: "#247: You Built It with AI - Here's Why It Isn’t Secure Yet"
source: "SecPro"
date: 2026-06-05
topic: security
tags: [appsec, vibe-coding, owasp, ai-security, authorization]
link: "https://secpro.substack.com/p/247-you-built-it-with-ai-heres-why"
gmail_thread: "19e98a388c83d4a6"
---

## Summary

The first of a three-part series on Dr. Katie Paxton-Fear's "Hack Before You Launch" workshop, about why AI-built ("vibe-coded") apps that work are often not secure. The workshop built a simple fantasy-shop app for a tabletop RPG with an AI tool; it met every requirement, but security testing quickly found problems, and they multiplied as features were added and the model lost track of the whole app. Only a few weakness classes trace back to the person prompting (authorisation rules, business logic); many come from choices the AI made on its own, such as dependencies, secrets and rate limits. The piece maps these onto the OWASP Top 10 and the OWASP LLM and GenAI guidance and argues for security testing as a standard lifecycle step rather than banning the tools.

## Key takeaways

- Functionality and security are separate checks: an app can pass every feature test while exposing data or allowing unauthorised access, because attackers probe for unintended behaviour, not intended behaviour.
- Early issues (outdated dependencies) were fixed easily; the stubborn ones were in authorisation, business logic and object-level access control (IDOR/BOLA), which got worse as the AI lost context of the growing app.
- Weaknesses the AI introduces without being asked: vulnerable dependencies, hard-coded or exposed secrets, missing rate limiting, information leaks from debug features, and injection flaws; review generated code for exactly these.
- Speed is the risk multiplier: AI moves code from idea to deployment faster than reviews happen, so security debt accumulates before anyone tests.
- Use the OWASP Top 10 for the web layer and the OWASP Top 10 for LLM Applications 2025 once the app adds agents, tools or model calls, since those widen the attack surface.

## Links

- [Hack Before You Launch (event page)](https://www.eventbrite.co.uk/e/hack-before-you-launch-tickets-1987679869998) — The workshop listing with its description and learning goals. (not read: fetch limit)
- [OWASP Top 10 Web Application Security Risks](https://owasp.org/www-project-top-ten/) — The standard awareness list of the most critical web app risks, from broken access control to injection. (not read: fetch limit)
- [OWASP Top 10 for LLM Applications 2025](https://genai.owasp.org/resource/owasp-top-10-for-llm-applications-2025/) — Risks specific to LLM apps such as prompt injection, sensitive information disclosure and excessive agency. (not read: fetch limit)
- [OWASP GenAI Security Project](https://genai.owasp.org/) — OWASP's hub of guidance, tools and community work on securing generative AI systems. (not read: fetch limit)
- [OWASP Top 10 GitHub repository](https://github.com/OWASP/Top10) — Source material and supporting documents for the OWASP Top 10. (not read: fetch limit)

## Worth learning next

- Testing object-level authorisation in your own Node.js APIs (every handler checks the caller owns the record), the class AI code gets wrong most.
- A pre-launch checklist for AI-generated services: dependency audit, secret scanning, rate limits, debug endpoints off, injection tests.

## Source

- Issue on the web: https://secpro.substack.com/p/247-you-built-it-with-ai-heres-why
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19e98a388c83d4a6)
