---
title: "Prompting for Engineers: Not ChatGPT Tips — Actual Engineering Prompts"
source: "Cracking the Tech Interview"
date: 2026-10-14
topic: llm-usage
tags: [prompt-engineering, prompting, structured-output, code-review, debugging]
link: "https://dglearning.substack.com/p/prompting-for-engineers-not-chatgpt"
gmail_thread: "1a138092cb639f40"
---

## Summary

The post argues that poor AI output for engineering work usually comes from vague prompts that leave the model to guess the stack, scale and constraints. It lays out seven parts of an engineering-grade prompt: role, context, task with a clear definition of done, constraints, output format, examples, and explicit "do not" instructions. It then gives six reusable patterns for debugging, multi-perspective code review, architecture discussion, structured extraction, incremental refactoring and adversarial testing. It ends with common mistakes and the point that writing a good prompt is the same skill as writing a good spec or ticket.

## Key takeaways

- State your stack, scale and existing constraints up front; the model cannot infer whether you serve 10 or 10 million requests.
- Give the task a verb and a measurable definition of done, and say what must not change (no new dependencies, no API contract breaks).
- Ask for an exact output format, e.g. "return only JSON matching this schema, use null if unknown", to make the model usable inside a pipeline.
- Review code through several personas in turn (security, performance, newcomer) to surface different classes of problems.
- For design work, have the model ask clarifying questions first and then offer several options with trade-offs.
- Refactor in small confirmed steps that keep tests green, and ask the model to attack a feature to find edge cases before launch.
- Split big asks into chained sub-prompts, critique the first answer, and keep a personal library of prompts that worked.

## Links

- [Prompting for Engineers: Not ChatGPT Tips — Actual Engineering Prompts](https://dglearning.substack.com/p/prompting-for-engineers-not-chatgpt) — The article itself, which has no outbound links. It breaks an engineering prompt into seven parts and gives six reusable patterns (debugging, multi-persona review, architecture, structured extraction, incremental refactoring, adversarial testing) plus common mistakes.

## Packages and tools

- [ChatGPT](https://chatgpt.com/) — OpenAI's chat assistant, named in the title as shorthand for casual consumer prompting that the post moves beyond. · area: ai-llm
- [PostgreSQL](https://www.postgresql.org/) — Open-source relational database, used in the post's example role prompt about high-traffic deployments. · area: databases-orms

## Worth learning next

- Turn the structured-extraction pattern into a Node.js log triage script that validates model output against a JSON schema before using it.
- Build a small prompt library for your own backend work (debugging Kafka consumers, reviewing Kubernetes manifests, designing APIs) and track which prompts produce usable first drafts.

## Source

- Issue on the web: https://dglearning.substack.com/p/prompting-for-engineers-not-chatgpt
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a138092cb639f40)
