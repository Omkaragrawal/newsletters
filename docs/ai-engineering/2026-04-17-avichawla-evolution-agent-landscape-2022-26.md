---
title: "Evolution of Agent Landscape From 2022-26"
source: "Daily Dose of Data Science"
date: 2026-04-17
topic: ai-engineering
tags: [agent-harness, ai-agents, context-engineering, agent-memory]
link: "https://blog.dailydoseofds.com/p/evolution-of-agent-landscape-from"
gmail_thread: "19d97beb4721193e"
---

## Summary

A short history of agent engineering in three phases: weights (2022), context (2023-24) and harness engineering (2025-26). The argument is that recent reliability gains come less from smarter models and more from the environment around them: persistent memory, skill files, protocols like MCP and A2A, sandboxes, approval gates and observability. It points to a review paper on "externalization" in LLM agents and the newsletter's own deep dive on agent harnesses.

## Key takeaways

- Weights encode knowledge in parameters (fast but rigid: one fact change means retraining); context stages it in prompts (flexible but ephemeral and lost-in-the-middle prone); harnesses externalise it into persistent infrastructure (reliable and governable).
- Each phase builds on the last rather than replacing it, but the centre of gravity has moved outward from the model.
- Example: a coding agent asked to implement, test and open a PR is fragile when repo structure, conventions and workflow state live in one prompt; with memory, skill files, schema-checked tool interfaces and a runtime that sequences steps and handles failures, the same model is far more reliable.
- Today's biggest wins come from better memory retrieval, sharper skill loading, tighter execution governance and context budget management.

## Links

- [Externalization in LLM Agents: A Unified Review of Memory, Skills, Protocols and Harness Engineering](https://arxiv.org/abs/2604.08224) — Review paper framing memory, skills, protocols and harnesses as ways of moving knowledge out of the model. (not read: fetch limit)
- [The Anatomy of an Agent Harness](https://blog.dailydoseofds.com/p/the-anatomy-of-an-agent-harness) — The newsletter's deep dive on the orchestration loop, tools, memory and context management that turn a stateless LLM into an agent. (not read: fetch limit)

## Packages and tools

- [SonarQube](https://www.sonarsource.com/products/sonarqube/) — Code quality and security analysis; its Agentic Analysis lets coding agents run CI-grade checks mid-task (sponsor). · area: testing

## Worth learning next

- MCP and A2A as the protocol layer of a harness, and how skill files differ from long system prompts.
- Context budget management for long agent runs (summaries, retrieval, tool output trimming).

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/evolution-of-agent-landscape-from
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19d97beb4721193e)
