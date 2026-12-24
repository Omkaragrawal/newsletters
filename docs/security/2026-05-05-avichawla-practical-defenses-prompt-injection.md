---
title: "5 Practical Defenses for Prompt Injection in LLMs"
source: "Daily Dose of Data Science"
date: 2026-05-05
topic: security
tags: [prompt-injection, agent-security, least-privilege, human-in-the-loop, owasp]
link: "https://blog.dailydoseofds.com/p/5-practical-defenses-for-prompt-injection"
gmail_thread: "19df51473c3f3bd9"
---

## Summary

Avi Chawla argues that a system-prompt line telling the model to ignore suspicious input is a behavioural constraint an attacker only has to beat once, and lays out five composable defences that move the boundary into the architecture: label untrusted content, rank instructions by trust, give agents least privilege, require human approval for sensitive actions, and split planning from execution. The issue opens with a sponsored segment on InsForge, an open-source backend that exposes auth, database and storage to coding agents as structured capabilities.

## Key takeaways

- Planner-executor separation is the strongest defence: a planner model reads untrusted data but has no tools; an executor has tools but only runs the planner's structured plan and never sees raw untrusted input (Dual LLM pattern, 2023; Google DeepMind's CaMeL formalises it with control-flow and information-flow integrity and nearly solves the AgentDojo benchmark).
- Least privilege is the easiest win: if the agent only reads email, never mount `send_email`; a successful injection can't call a tool that isn't there.
- Label untrusted text before it enters the prompt (for example wrap it in `<Untrusted>` delimiters, or Base64-encode it) so the model gets a structural signal that it is data; "spotlighting" research shows even simple delimiters cut attack success.
- Instruction hierarchy: developer/system instructions outrank user messages, which outrank tool outputs and retrieved documents; a fetched web page must never override a developer constraint.
- Human approval for sending, modifying or buying doesn't stop injection but stops the harm; apply it to high-risk actions only to limit friction.
- No single defence is enough; layer all five. OWASP ranks prompt injection the top risk for LLM apps.
- Inconsistency: the issue credits "Google's Spotlight research", but the spotlighting paper came from Microsoft researchers.

## Links

This single-article issue links only to a sponsor and the author's course. The research it cites:

- [Defending Against Indirect Prompt Injection Attacks With Spotlighting](https://arxiv.org/abs/2403.14720) — Paper on delimiting, datamarking and encoding untrusted input so models treat it as data. (not read: fetch limit)
- [The Instruction Hierarchy: Training LLMs to Prioritize Privileged Instructions](https://arxiv.org/abs/2404.13208) — OpenAI paper training models to follow a ranked order of system, user and tool instructions. (not read: fetch limit)
- [Defeating Prompt Injections by Design (CaMeL)](https://arxiv.org/abs/2503.18813) — Google DeepMind's planner/executor system that keeps untrusted data from steering control flow. (not read: fetch limit)
- [The Dual LLM pattern for building AI assistants that can resist prompt injection](https://simonwillison.net/2023/Apr/25/dual-llm-pattern/) — Simon Willison's 2023 proposal of a privileged planning LLM and a quarantined LLM that handles untrusted content. (not read: fetch limit)
- [OWASP Top 10 for LLM Applications](https://genai.owasp.org/llm-top-10/) — OWASP's list of top LLM risks, with prompt injection first. (not read: fetch limit)

## Packages and tools

- [InsForge](https://github.com/InsForge/InsForge) — Open-source (Apache 2.0) backend exposing auth, database, storage and AI primitives to coding agents as structured, machine-readable capabilities (sponsor). · area: ai-llm
- [AgentDojo](https://github.com/ethz-spylab/agentdojo) — Benchmark for prompt-injection attacks and defences on tool-using agents. · area: security

## Worth learning next

- Per-request tool scoping in your agent framework: mount only the tools a task needs, read-only by default.
- A planner/executor prototype in Node.js where the executor accepts only a typed plan (validated with a schema) and never raw retrieved text.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/5-practical-defenses-for-prompt-injection
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19df51473c3f3bd9)
