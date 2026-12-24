---
title: "Giving agents dynamic autonomy"
source: "Refactoring"
date: 2026-08-26
topic: llm-usage
tags: [coding-agents, human-in-the-loop, autonomy, code-review, incidents]
link: "https://refactoring.fm/p/giving-agents-dynamic-autonomy"
gmail_thread: "1a03cc9c61cc7d3b"
---

## Summary

A paid case study (only the opening section is in the email) on how the team at Unblocked, which builds a context engine for coding agents, runs its own AI workflows. The core idea is a dynamic autonomy slider: instead of hard-coding human gates into each workflow, every agent run is scored for risk and confidence, and that score decides how far the agent goes on its own. The full piece also covers a "vibe check" skill, AI-assisted incident handling, their open-source cookbook of skills and delivery metrics, but those parts are behind the paywall.

## Key takeaways

- Score each agent run on two questions (how confident is it that the job is real and doable, and how risky is the change) and route by the result instead of using fixed human gates.
- Example routing for a bug report from support chat or telemetry: high risk and low confidence becomes a ticket for a human; the middle band (about 50 to 70%) messages a person in Slack with the context attached; low risk and high confidence writes the code and opens a PR.
- The same scoring applies to PRs: low-risk changes can merge without human review, high-risk ones pull a reviewer in.
- Fixed gates fail both ways: safe work waits in a queue, and risky work slips through when the gate doesn't fit the case.
- For incidents, humans stay in charge of the response, while the agent can take more of the cleanup afterwards. (from the agenda only)

## Links

- [Giving agents dynamic autonomy](https://refactoring.fm/p/giving-agents-dynamic-autonomy) — The essay itself; the dynamic-autonomy section was read from the email, the two case studies, cookbook section and delivery numbers are paid. (not read: paywall)
- [Unblocked skills docs](https://docs.getunblocked.com/unblocked-mcp/skills) — Unblocked's agent skills, the public recipes the essay says the team maintains and lets readers fork. (not read: fetch limit)

## Packages and tools

- [Unblocked](https://docs.getunblocked.com/unblocked-mcp/skills) — Context engine that turns a team's code, docs, tickets and chats into context for coding agents, with an MCP server and skills. · area: ai-llm
- [Datadog](https://www.datadoghq.com/) — Observability platform named as one source of bug reports that feed the scored agent workflow. · area: observability

## Worth learning next

- Designing risk and confidence scores for automated changes (blast radius, files touched, test coverage) and wiring them into CI merge rules.
- Human-in-the-loop patterns for coding agents: when to open a PR, when to ask in Slack, when to stop at a ticket.

## Source

- Issue on the web: https://refactoring.fm/p/giving-agents-dynamic-autonomy
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a03cc9c61cc7d3b)
