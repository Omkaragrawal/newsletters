---
title: "System 1 vs. System 2 Agent Harnesses, clearly explained"
source: "Daily Dose of Data Science"
date: 2026-09-29
topic: ai-engineering
tags: [agents, agent-harness, model-routing, mixture-of-experts, inference]
link: "https://blog.dailydoseofds.com/p/system-1-vs-system-2-agent-harnesses"
gmail_thread: "1a0e9608a6dcccd8"
---

## Summary

Three parts. A sponsored intro to Beacon, an open-source memory layer that captures sessions across coding agents and lets you hand a session off to another agent via a written brief. The main piece contrasts System 1 harnesses (the model makes a bounded choice, like a category, route or score, and code checks confidence and policy) with System 2 harnesses (the model plans multi-step work while a guarded router controls tools, budgets and stop conditions), and introduces HarnessRouter's Unified Harness Protocol to run both behind one task API. Finally, an interview question on why swapping a dense FFN for a top-2 MoE can raise latency despite fewer FLOPs.

## Key takeaways

- Use System 1 (bounded judgments with typed outputs and confidence gates) for intent classification, routing, risk gates and reranking; use System 2 only when the path cannot be specified upfront.
- In both, the model should never hold authority: tool permissions, budgets, stop conditions and final execution stay in application code.
- The difference is control flow, not model size; most production apps need both patterns.
- MoE cuts FLOPs per token, but tokens routed to experts on other GPUs or servers need all-to-all activation transfers over NVLink or the network, which can erase the saving.
- Reduce MoE latency by placing hot experts in the same server, balancing routing so no GPU lags, and overlapping communication with local compute.
- Portable handoff briefs (goal, progress, files, commands) let work move between coding agents without restarting.

## Links

- [System 1 vs. System 2 Agent Harnesses](https://blog.dailydoseofds.com/p/system-1-vs-system-2-agent-harnesses) — the post itself; links to the HarnessRouter article and the MoE inference piece were tracking redirects that could not be resolved.

## Packages and tools

- [HarnessRouter](https://github.com/HarnessRouter/harnessrouter) — Infrastructure layer giving one task/session API across decision models and agent harnesses. · area: ai-llm
- [agent-beacon](https://github.com/Asymptote-Labs/agent-beacon) — Open-source memory layer and cross-agent session handoff for coding agents (sponsor). · area: ai-llm

## Worth learning next

- Confidence thresholds and escalation paths for classifier-style LLM calls.
- Expert parallelism and all-to-all communication in MoE serving.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/system-1-vs-system-2-agent-harnesses
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0e9608a6dcccd8)
