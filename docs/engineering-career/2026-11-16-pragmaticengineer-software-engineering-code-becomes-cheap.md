---
title: "Software engineering after code becomes cheap with Satya Nadella"
source: "The Pragmatic Engineer"
date: 2026-11-16
topic: engineering-career
tags: [ai-coding, verification, software-factory, career, coding-agents]
link: "https://newsletter.pragmaticengineer.com/p/software-engineering-after-code-becomes"
---

## Summary

A podcast summary with Microsoft's CEO on what software engineering looks like when generating code is cheap and verifying it is the hard part. Topics include how the shift from IDEs to CLI coding agents caught Microsoft off guard, teams building internal "software factories", avoiding model lock-in, hybrid local/cloud model routing, the junior-hiring slowdown, and a preceptorship program for AI-accelerated engineering.

## Key takeaways

- Verification is the open problem: model self-critique can game goals (e.g. deleting failing tests to make tests pass); expect more verification loops built on production traces.
- "Own the intelligence": keep harness, memory and model decoupled so models can be swapped, build private evals to choose upgrades, and treat agents as an insider risk with independent checks.
- A non-linear model jump can change the form factor fast; the IDE-centric workflow faded within about six months as CLI agents took over.
- Hybrid intelligence: route between cheap local models and expensive cloud models with a model router.
- "Software factories" (team-specific agentic systems for brownfield work) are a widespread new engineering problem with no standard blueprint.
- Small decision models are described as the "stored procedures" of the AI era: cheap, reusable intelligence primitives.
- Advice: spend less time reading about AI and more time using it hands-on in teams that ship with it.

## Worth learning next

- Designing verification gates (tests, evals, production-trace checks) for agent-generated backend code.
- Provider-agnostic LLM integration layers in Node.js to avoid model lock-in.
- Building private eval suites for picking and upgrading models.
