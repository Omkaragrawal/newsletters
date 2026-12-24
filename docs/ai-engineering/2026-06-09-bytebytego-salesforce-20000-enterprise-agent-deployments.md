---
title: "What Salesforce Learned from 20,000 Enterprise Agent Deployments"
source: "ByteByteGo"
date: 2026-06-09
topic: ai-engineering
tags: [ai-agents, guardrails, context-engineering, agents-in-production, evals]
link: "https://blog.bytebytego.com/p/what-salesforce-learned-from-20000"
gmail_thread: "19eacf0270a85b33"
---

## Summary

An interview-based write-up with Salesforce's Agentforce product head on what separates enterprise agents that deliver value from ones that stall after a demo, drawn from 20,000+ customers in production and a support agent with 3M+ conversations. The core claim: with agents, about 90% of the work comes after go-live. Pre-launch, pick a small use case, tie it to one KPI and build input and output guardrails. Post-launch, run a fast transcript triage loop and avoid three anti-patterns: using LLM reasoning for deterministic flows, prompting harder instead of encoding policy, and stuffing context with whole API responses.

## Key takeaways

- If a flow can be drawn as a flowchart, make it code, not a prompt: deterministic steps like "where's my order" (look up order, status, shipment) should run as fixed tool calls, with the LLM kept for ambiguity and phrasing.
- Shouting in prompts ("NEVER", bold, capitals) is unreliable; encode business rules as explicit conditionals (for example, "if state is Hawaii, return this response").
- Right-size context: trimming a get_orders response from ~100K tokens to ~2K (ID, status, delivery date, tracking) made the agent both faster and more accurate; retrieve policy sections, not whole documents.
- Triage transcripts into four buckets with different fixes: tone (system prompt), logic errors (tools/instructions, or script the flow), data quality (send back to content owners; the support agent grounds on 135K articles, some stale) and coverage gaps (expand scope or escalate cleanly with context).
- Tie each agent to one business KPI such as containment rate (cases resolved with no human follow-up and no repeat contact); the KPI decides which transcript issues get fixed first. Feedback-loop speed is what gets pilots approved to scale.
- Guard both directions: input (controlled retrieval layer, zero data retention, models hosted inside the trust boundary) and output (validate tool and sub-agent names, grounding checks, content filtering). Data masking is off by default for agents because it removes context they need to reason.
- Decouple agent logic, tools and policies from the chat UI: multi-day tasks, background agents and voice/email channels are next, as are three-level parent/sub-agent hierarchies with narrower scopes.

## Links

- [What is an Agentic Work Unit (AWU)?](https://salesforce.com/agentforce/agentic-work-units) — Salesforce's measure of discrete, meaningful work completed by an agent, meant to count resolved intents rather than raw interactions. (not read: fetch limit)

## Packages and tools

- [Agentforce](https://www.salesforce.com/agentforce/) — Salesforce's enterprise agent platform; adds Agent Script (TypeScript-based deterministic control flow next to LLM reasoning) and Hybrid Reasoning. · area: ai-llm

## Worth learning next

- Take one agent tool that returns a large JSON payload and project it down to the fields the agent needs; compare accuracy and latency.
- Design a hybrid agent in Node.js where intent routing picks a fixed tool sequence for known flows and falls back to LLM planning otherwise.
- Define a containment-style KPI and a transcript triage process before shipping an internal agent.

## Source

- Issue on the web: https://blog.bytebytego.com/p/what-salesforce-learned-from-20000
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19eacf0270a85b33)
