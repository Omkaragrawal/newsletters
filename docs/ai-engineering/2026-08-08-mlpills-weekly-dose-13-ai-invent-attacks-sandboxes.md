---
title: "Weekly Dose #13 - When AI Can Invent Attacks, Sandboxes Are Not Enough"
source: "Machine Learning Pills"
date: 2026-08-08
topic: ai-engineering
tags: [ai-news, agent-security, sandboxing, coding-agents, ai-regulation]
link: "https://mlpills.substack.com/p/weekly-dose-13-when-ai-can-invent"
gmail_thread: "19fe26e923d15633"
---

## Summary

A security-heavy builder digest for 1 to 8 August 2026 with five stories and a practical takeaway for each. OpenAI slowed work on its next frontier model, Astra, because it could not rule out the "Critical" cyber threshold; Meta launched the Muse Code coding agent with a cheaper tier that trades price for data use; the EU AI Act's Article 50 transparency duties started applying; a Black Hat talk showed an exploit chain out of ChatGPT's code sandbox; and two Black Hat talks showed AI systems inventing new attack techniques and finding 100+ logic bugs in Chrome and Android.

## Key takeaways

- Treat an agent's code-execution environment as a hostile tenant: the researcher-reported ChatGPT sandbox chain combined file-parsing abuse, Jupyter execution and shared infrastructure to reach cross-tenant data, so test isolation, credentials and egress independently of model guardrails.
- Model availability is now a security dependency: under OpenAI's Preparedness Framework a "Critical" cyber model needs safeguards during development, not only before release, so track capability tier and keep fallback routes in your model router.
- Coding-agent pricing is a data-governance choice: Muse Spark 1.2 costs $1.25 input, $0.15 cached input and $4.25 output per million tokens, and a discounted tier lets Meta use your activity, so review data terms per tier before pointing an agent at private repos.
- EU AI Act Article 50 (from 2 August 2026) requires telling users they talk to AI and machine-readable marking of synthetic media; source code and machine-to-machine output are outside the marking duty, a grace period to 2 December 2026 covers only marking for systems already on the market, and fines reach EUR 15M or 3% of turnover.
- AI vulnerability research is moving from finding known bug patterns to exploring new ones (PortSwigger's HTTP Terminator for HTTP desync, Tencent Xuanwu's LLM pipeline for logic bugs), so shorten the find-validate-patch loop.

## Links

- [Weekly Dose #13](https://mlpills.substack.com/p/weekly-dose-13-when-ai-can-invent) — The issue on the web; the email has no outbound content links, the stories cite Axios, Meta, the European Commission and Black Hat talk abstracts in text only.

## Packages and tools

- [Muse Code](https://research.meta.ai/blog/introducing-muse-code-and-muse-spark-1-2) — Meta's first dedicated terminal coding agent (beta), powered by Muse Spark 1.2, competing with Claude Code and Codex · area: ai-llm

## Worth learning next

- How to isolate an agent's code sandbox: gVisor or Firecracker, no shared credentials, default-deny network egress.
- HTTP request smuggling / desync attacks and how a Node.js service behind a proxy can be exposed.

## Source

- Issue on the web: https://mlpills.substack.com/p/weekly-dose-13-when-ai-can-invent
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19fe26e923d15633)
