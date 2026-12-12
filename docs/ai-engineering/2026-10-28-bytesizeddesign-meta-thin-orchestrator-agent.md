---
title: "Meta's Smartest Agent Was the Problem. The Dumb One Fixed It"
source: "Byte-Sized Design"
date: 2026-10-28
topic: ai-engineering
tags: [multi-agent, agent-design, context-engineering, case-study]
link: "https://read.bytesizeddesign.com/p/meta-thin-orchestrator-agent-router"
gmail_thread: "1a1806215938ed56"
---

## Summary

A case study of Meta's agent for onboarding new data columns into recommendation pipelines (config-as-code across three repos, three languages and up to six stages). A single all-knowing agent with every schema and rule loaded worked in demos but hallucinated in production by mixing one subsystem's conventions into another. Meta replaced it with a deterministic orchestrator that does no domain work, 14 narrowly scoped specialist subagents, and fixed workflow templates per use case, cutting column config prep from days to under an hour.

## Key takeaways

- More context made the agent worse: knowledge leaked across subsystems. A single-agent v2 hit 70-80% success only with a hand-written prompt per job, and 10-20% without it, meaning the human was doing the orchestration.
- The orchestrator (~1,300 lines) runs seven steps per request: read the subagent's instruction file, check for existing targets (dedupe), gather required fields, auto-discover inferable facts, run a reliability gate (warnings, required reviewers), delegate, then handle results. Only the delegation step calls a model.
- 14 subagents each load only their own domain (schema registry, per-data-source population codegen, validation/build), so one can't misapply another's patterns.
- Workflow templates are fixed state machines that sequence subagents differently for 20+ use cases.
- Results: prep went from 3-4 days manual, to ~1 day with a config-driven system, to under an hour; about two-thirds of changes land without significant human edits. A cited Mount Sinai preprint saw 65.3% vs 16.6% accuracy at 80-task batches for orchestrated vs single agents, with up to 65x fewer tokens.
- General rule: for each component decide whether it makes a routing decision (deterministic code) or a reasoning decision (an LLM in the smallest context that can do the job). A big single agent degrades like a monolith.

## Links

- [Meta's Smartest Agent Was the Problem. The Dumb One Fixed It](https://read.bytesizeddesign.com/p/meta-thin-orchestrator-agent-router) — The post itself, a paid issue whose emailed preview stops after describing the 14 isolated subagents. The visible part links only to an earlier Byte-Sized Design issue and names a Mount Sinai preprint without a link, so there are no outbound references to list.

## Worth learning next

- Implementing agent workflows as explicit state machines (e.g. LangGraph or a plain TypeScript state machine) with LLM calls only at reasoning nodes.
- Scoping tools and instructions per subagent to limit context interference.

## Source

- Issue on the web: https://read.bytesizeddesign.com/p/meta-thin-orchestrator-agent-router
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a1806215938ed56)
