---
title: "Cracking Agentic AI System Design Interviews 2027"
source: "AI Engineering Insider"
date: 2026-12-14
topic: ai-engineering
tags: [ai-agents, agent-design, system-design-interview, agent-security, evals, mcp]
link: "https://aiengineeringinsider.substack.com/p/cracking-agentic-ai-system-design"
gmail_thread: "1a270cbc3bb78269"
---

## Summary

Study notes on a book about agentic AI system design and its open-source lab. The framing is that an agent is a control system inside a distributed system, holding credentials and deciding with a mostly-right function. The post gives the core design rules, a 13-week build-first roadmap mapped to the lab's chapters, and 50 interview questions with hints (no answers).

## Key takeaways

- Bound every agent loop four independent ways: a step ceiling, a token budget, a wall-clock deadline and a no-progress detector. In multi-agent setups pass one shared budget in a typed handoff envelope; per-agent budgets multiply spend and miss delegation loops between agents.
- The model never touches the environment directly: a tool gateway is the security boundary, not the prompt. Return typed tool results (success, empty, invalid, denied, unavailable); mixing up empty and unavailable causes retry storms, and denied vs invalid teaches the agent to route around policy.
- Design at the lowest agency level that meets the need (often a router in front of fixed workflows), and design in a fixed order: requirements as numbers, the oracle, state, action space, control pattern, failure ladder, measurement.
- Input tokens grow roughly with the square of step count because history is resent each step; prompt prefix caching is the biggest cost lever and breaks silently, for example from a timestamp at the top of the system prompt.
- Memory is a write problem: store conclusions with provenance and supersede changed facts instead of deleting them. Assemble context per section with budgets; global truncation silently drops system instructions.
- The lethal trifecta (private data + untrusted content + a way to send data out) in one identity means anyone who gets text in front of the agent can exfiltrate data; split identities. Effective authority should be the intersection of user, agent and task; token exchange should only narrow scope.
- Long-running agents need an append-only progress ledger, compaction that never touches the goal, and leases with fencing tokens, because a lease alone doesn't stop two workers committing the same step. At 0.999 per-step success, 5,000 steps almost never finishes, so make units small, checkable and resumable.

## Links

- [Cracking Agentic AI System Design Interviews 2027](https://aiengineeringinsider.substack.com/p/cracking-agentic-ai-system-design) — The post itself, read from the email: design principles, a 13-week roadmap and 50 drill questions with hints (part is for paid subscribers).
- [agentic-ai-lab](https://github.com/aiengineeringinsider/agentic-ai-lab) — MIT-licensed companion code for the book, organised by chapter; each chapter has a Streamlit lab that runs its tests and demo. Model calls go to a local Ollama server if present, otherwise deterministic offline responses, so no API keys are needed.

## Packages and tools

- [agentic-ai-lab](https://github.com/aiengineeringinsider/agentic-ai-lab) — Runnable per-chapter labs for agent design (bounded loop, tool gateway, context assembler, memory service, eval harness, telemetry). · area: ai-llm
- [Streamlit](https://streamlit.io/) — Python app framework; each lab chapter ships a Streamlit app. · area: frontend-ui
- [Ollama](https://ollama.com/) — Runs small models locally; optional backend for the lab. · area: ai-llm
- [pytest](https://docs.pytest.org/) — Python test runner used by the lab. · area: testing

## Worth learning next

- Fencing tokens and leases for resumable long-running jobs (the same problem as exactly-once Kafka consumers and distributed locks).
- Building a typed tool gateway in Node.js with schema validation (zod) and per-call authorisation, plus cost-per-span tracing with OpenTelemetry.

## Source

- Issue on the web: https://aiengineeringinsider.substack.com/p/cracking-agentic-ai-system-design
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a270cbc3bb78269)
