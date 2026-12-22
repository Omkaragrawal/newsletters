---
title: "A language model gives you no stack trace when it's wrong"
source: "newline"
date: 2026-09-25
topic: ai-engineering
tags: [agent-harness, guardrails, context-engineering, evals]
link: ""
gmail_thread: "1a0d50f9e7707ab8"
---

## Summary

A short newline mail arguing that LLMs fail silently: a wrong answer looks as confident as a right one, with no exception or red build. Because the model cannot report its own failure, the surrounding harness has to, and the mail names three places it adds checks: the system prompt treated as a specification, context management, and guardrails around actions. It ends by pointing to a YouTube video that also covers evaluating the whole system.

## Key takeaways

- The question shifts from "did it run?" to "how do I know it is correct, and how often is it wrong?", so correctness checks must live in the system around the model.
- Treat the production system prompt as a behavioural contract (role, constraints, tool instructions, examples, edge cases, safety rules); real ones can reach about 1,000 lines.
- The harness decides at each step what context the model needs, what to summarise and what to drop; without that, agents repeat work or follow stale instructions, and even huge windows suffer context rot.
- Guardrails sit between proposal and execution: check permissions, validate inputs, block unsafe operations and route high-risk steps to a human.

## Links

- [If I Were Starting Over as an AI Engineer in 2026](https://www.youtube.com/watch?v=k_csjkIQNCM) — newline's video that expands on prompts as specs, context, guardrails and system-specific evals (not read: from issue text)

## Worth learning next

- Building an eval set for your own LLM feature and running it in CI like unit tests.
- Permission and approval layers for tool-calling agents in a Node.js backend.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0d50f9e7707ab8)
