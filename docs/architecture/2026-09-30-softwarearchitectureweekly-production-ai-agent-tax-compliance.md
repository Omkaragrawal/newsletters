---
title: "How We Built a Production AI Agent for Tax Compliance: Architecture, Guardrails, and What It Costs"
source: "Architecture Weekly"
date: 2026-09-30
topic: architecture
tags: [agents, langgraph, system-prompts, guardrails, production-ai]
link: "https://softwarearchitectureweekly.substack.com/p/how-we-built-a-production-ai-agent"
gmail_thread: "1a0f37187972087d"
---

## Summary

A case study of building a production AI agent that guides marketplace customers through DAC7 tax reporting (combining payout, seller profile, tax ID and address data into a submittable report). It starts from the agent's goal and the business process, uses the "agent blueprint" of agent loop, LLM with system prompt, tools and cross-cutting concerns, and picks LangGraph for the loop, history, tool calls, persistence, human-in-the-loop and observability callbacks. The first knowledge-base Q&A system prompt turned out to be "upside down" because the goal was producing the report, not answering questions. The email stops before the goal-oriented prompt, write-approval wrapper, security rules and cost breakdown (free preview only).

## Key takeaways

- Define the agent's end goal and map the real business process first; an agent that doesn't understand how the outcome is produced is useless.
- Distinguish a fixed AI-powered workflow (for example mapping dataset columns to report fields) from an agent where the model drives the steps.
- Don't hand-build the loop: use an agent SDK that handles conversation history, tool calls, persistence, human-in-the-loop and observability hooks.
- Write system prompts around the outcome the user needs, not around answering questions; internal testing caught this before evals did.
- Let the agent propose writes but require approval to execute them, and enforce security rules in code rather than in the prompt.

## Links

- [How We Built a Production AI Agent for Tax Compliance](https://softwarearchitectureweekly.substack.com/p/how-we-built-a-production-ai-agent) — the full post; the link to the author's agent blueprint article was a tracking redirect that could not be resolved.

## Packages and tools

- [LangGraph](https://github.com/langchain-ai/langgraph) — Agent framework used for the loop, persistence and human-in-the-loop. · area: ai-llm

## Worth learning next

- LangGraph checkpointers and interrupt-based approvals.
- Enforcing tenant isolation for agent tool calls in code.

## Source

- Issue on the web: https://softwarearchitectureweekly.substack.com/p/how-we-built-a-production-ai-agent
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0f37187972087d)
