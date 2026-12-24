---
title: "Best Practices for Building AI Agents That Work in Production"
source: "ByteByteGo"
date: 2026-07-22
topic: ai-engineering
tags: [agents-in-production, agent-architecture, context-engineering, agent-reliability, multi-agent]
link: "https://blog.bytebytego.com/p/best-practices-for-building-ai-agents"
gmail_thread: "19f8a7b1c12862bd"
---

## Summary

ByteByteGo distils the Twelve-Factor Agents principles and lessons from Anthropic, Cognition and Intercom into four areas: context (what the model sees each call), control flow (deterministic code owns the loop and its stop conditions), state (kept in software while the model stays stateless) and scope (narrow, supervised agents). It starts from the naive "model in a loop" agent, explains why it fails under real traffic, maps each failure to a practice, and ends with the single-versus-multi-agent debate and the Bitter Lesson argument against over-engineering.

## Key takeaways

- Errors compound across steps: 95% per-step accuracy over 20 chained steps gives roughly a one-in-three chance that everything is right, which is why production agents are mostly deterministic code calling the model at two or three judgement points.
- Every loop needs an escape hatch: a max iteration count, a timeout and explicit completion conditions, so a confused model can't burn tokens indefinitely.
- Own your prompts (versioned, reviewed, tested in your codebase, not hidden in a framework) and own the context window: prune to what the current step needs, because relevance beats volume.
- Treat tool definitions as interface design: precise names and input schemas make the model pick the right tool and fill arguments correctly.
- Keep the model stateless and store the plan, progress and conversation in serializable storage, rebuilding context each call; that gives pause/resume, crash recovery and horizontal scaling, and keeps the model's view aligned with ground truth. Model it as `(state, event) -> (next state, action)`.
- Design human handoff as a first-class step (sensitive action, low confidence, customer asks), with the state needed to brief the person.
- Hallucinations reach customers: Cursor's support bot invented a one-device rule and caused cancellations, and Air Canada was held liable for a bereavement fare its chatbot made up; reported hallucination rates range from 3% to 27%.
- Single vs multi-agent converged on one orchestrator that owns full context and spawns short-lived, isolated sub-agents returning summaries; Anthropic's multi-agent research system used about 15x the tokens for about 90% better scores on some tasks, so autonomy has to earn its cost.

## Links

- [The Twelve-Factor App](https://12factor.net/) — The 2011 principles for building web services that deploy and scale reliably, which inspired the agent version. (not read: fetch limit)
- [12-Factor Agents (HumanLayer)](https://github.com/humanlayer/12-factor-agents) — Principles for production LLM apps: own your prompts, context window and control flow, keep agents small and stateless. (not read: fetch limit)
- [Building effective agents (Anthropic)](https://www.anthropic.com/engineering/building-effective-agents) — Anthropic's guidance to start with simple workflows and add agentic autonomy only where needed. (not read: fetch limit)
- [How we built our multi-agent research system (Anthropic)](https://www.anthropic.com/engineering/multi-agent-research-system) — Orchestrator plus parallel sub-agents for research, at about 15x the tokens of single-agent chat. (not read: fetch limit)
- [Don't Build Multi-Agents (Cognition)](https://cognition.ai/blog/dont-build-multi-agents) — Devin's team arguing that parallel sub-agents make conflicting decisions without shared context. (not read: fetch limit)
- [The Bitter Lesson (Rich Sutton)](http://www.incompleteideas.net/IncIdeas/BitterLesson.html) — General methods that scale with compute beat hand-crafted techniques over time. (not read: fetch limit)
- Intercom's "What's new with Fin 3", eWeek on the Cursor support-bot incident and AI Business on the Air Canada chatbot ruling are also cited; only tracking links were in the email. (not read: failed)

## Packages and tools

- [12-factor-agents](https://github.com/humanlayer/12-factor-agents) — HumanLayer's reference principles and examples for production agents. · area: ai-llm
- [Intercom Fin](https://fin.ai/) — Customer service agent whose Procedures mix natural-language reasoning with deterministic steps, code snippets and approval checkpoints. · area: ai-llm

## Worth learning next

- Build an agent loop in Node.js where the loop, iteration cap and timeout live in code, state is persisted to Postgres or Redis between steps, and the model only returns a typed JSON decision.
- Orchestrator/sub-agent patterns and how to pass compact summaries back instead of full context.

## Source

- Issue on the web: https://blog.bytebytego.com/p/best-practices-for-building-ai-agents
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19f8a7b1c12862bd)
